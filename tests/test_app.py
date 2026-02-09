from http import HTTPStatus


def deve_retornar_mensagem(client):

    response = client.get('/')
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'Olá Mundo'}


def test_create_user(client):

    response = client.post(
        '/users/',
        json={
            'username': 'gabriel',
            'email': 'gabM@example.com',
            'password': 'senha',
        },
    )
    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == {
        'username': 'gabriel',
        'email': 'gabM@example.com',
        'id': 1,
    }


def test_read_users(client):
    response = client.get('/users/')

    assert response.status_code == HTTPStatus.OK

    assert response.json() == {
        'users': [
            {
                'username': 'gabriel',
                'email': 'gabM@example.com',
                'id': 1,
            }
        ]
    }


def test_update_user(client):

    response = client.put(
        '/users/1',
        json={
            'username': 'livia',
            'email': 'livia@example.com',
            'password': 'segredo',
        },
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'username': 'livia',
        'email': 'livia@example.com',
        'id': 1,
    }


def test_delete_user_NOT_FOUND(client):

    response = client.delete('/users/100')
    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'User not found.'}


def test_delete_user(client):
    response = client.delete('/users/1')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'username': 'livia',
        'email': 'livia@example.com',
        'id': 1,
    }


def test_update_user_NOT_FOUND(client):

    user_to_delete = {
        'username': 'novogabriel',
        'email': 'monteiro@example.com',
        'password': 'novosegredo',
    }

    response = client.put('/users/20', json=user_to_delete)

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'User not found.'}
