"""Run from repository root in a fresh pytest process."""
import os
import sys
import re
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

if 'database' in sys.modules:
    raise RuntimeError('Run PRO-15 separately to ensure isolation')
os.environ['DATABASE_URL'] = 'sqlite+aiosqlite:///:memory:'
from main import app, engine, Base, models
from database import async_session

engine.echo = False
form = dict(hunter_fio='Тестов Тест', animal_type='Лось')
issue = '/permissions/issue'


async def reset():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)


async def seed():
    async with async_session() as db:
        db.add_all([models.Quota(animal_type=k, current=c, total=t)
                    for k, c, t in [('Лось', 2, 8), ('Кабан', 1, 4)]])
        await db.commit()


@pytest.fixture
def client():
    assert engine.url.database == ':memory:'
    with TestClient(app, raise_server_exceptions=False) as c:
        c.portal.call(reset)
        yield c
        c.portal.call(engine.dispose)


@pytest.mark.parametrize('case', range(1, 21), ids=lambda i: f'TC-{i:02}')
def test_flow(client, case):
    c = client
    if case <= 3:
        url = ['/reports','/map','/hunters'][case-1]
        r = c.get(url)
        assert r.status_code == 200 and r.content.strip(), (url,r.status_code,len(r.content))
    elif case == 4:
        assert c.get('/').context['stats']['total_limit'] == 0
    elif case <= 8:
        c.portal.call(seed)
        if case == 5:
            assert c.get('/reports').context['report_data'] == dict(
                labels=['Лось','Кабан'], current=[2,1], total=[8,4])
        else:
            key, expected = [('total_harvested',3), ('total_limit',12),
                             ('progress_percent',25.0)][case-6]
            assert c.get('/').context['stats'][key] == expected
    elif case <= 10:
        field = ['hunter_fio','animal_type'][case-9]
        assert c.post(issue,data={**form, field:'   '}, follow_redirects=False).status_code == 422
    elif case <= 12:
        field = ['hunter_fio','animal_type'][case-11]
        assert c.post(issue,data={k:v for k,v in form.items() if k!=field}).status_code == 422
    elif case == 13:
        assert c.post('/api/permissions/UNKNOWN/revoke').status_code == 404
    else:
        with patch('main.random.randint',return_value=1234):
            r = c.post(issue,data=form,follow_redirects=False)
            assert r.status_code == 303 and r.headers['location']=='/permissions'
            if case == 14:
                return
            if case == 15:
                second = c.post(issue,data=form,follow_redirects=False)
                assert second.status_code in (303,409), second.status_code
        page = c.get('/permissions').text
        number = re.search(r'РЗР-2026-1234', page).group()
        if case == 16:
            assert all(value in page for value in form.values())
        elif case == 17:
            assert c.get('/').context['stats']['active_permissions']==1
        elif case >= 18:
            assert c.post(f'/api/permissions/{number}/revoke').json()['success']
            if case == 19:
                assert 'Завершено' in c.get('/permissions').text
            if case == 20:
                assert c.get('/').context['stats']['active_permissions']==0


@pytest.mark.parametrize('case', range(21,33), ids=lambda i:f'TC-{i}')
def test_registry(client,case):
    c=client
    if case<=25:
        url=['/','/permissions','/map','/hunters','/reports'][case-21]
        assert f'href="{url}"' in c.get('/').text
    elif case==26:
        assert c.get('/permissions').context['permissions']==[]
    elif case==27:
        assert c.get('/reports').context['report_data']==dict(labels=[],current=[],total=[])
    elif case==28:
        assert c.get(issue).status_code==405
    elif case==29:
        assert c.get('/').context['stats']['active_permissions']==0
    else:
        with patch('main.random.randint',side_effect=[1001,1002]):
            for animal in ['Лось','Кабан']:
                assert c.post(issue,data={**form,'animal_type':animal}).status_code==200
        if case==30:
            assert [p.animal for p in c.get('/permissions').context['permissions']]==['Кабан','Лось']
        if case==31:
            hunters=c.get('/hunters').context['hunters']
            assert len(hunters)==1 and hunters[0].total_permits==2
        if case==32:
            assert c.post('/api/permissions/РЗР-2026-1001/revoke').status_code==200
            assert c.get('/').context['stats']['active_permissions']==1
