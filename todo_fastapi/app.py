from http import HTTPStatus

from fastapi import FastAPI, HTTPException

from todo_fastapi.schemas import UserDb, UserList, UserPublic, UserSchema

app = FastAPI()

database = []


@app.get('/', response_model=UserPublic, status_code=HTTPStatus.OK)
def read_root():
    return {'message': 'Olá Mundo.'}


@app.get('/users/', status_code=HTTPStatus.OK, response_model=UserList)
def read_users():
    print(database)
    return {'users': database}


@app.post('/users/', status_code=HTTPStatus.CREATED, response_model=UserPublic)
def create_user(user: UserSchema):
    user_with_id = UserDb(**user.model_dump(), id=len(database) + 1)

    database.append(user_with_id)

    return user_with_id


@app.put(
    '/users/{user_id}', status_code=HTTPStatus.OK, response_model=UserPublic
)
def update_user(user_id: int, user: UserSchema):
    user_with_id = UserDb(**user.model_dump(), id=user_id)

    if user_id < 1 or user_id > len(database):
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail='User not found.'
        )

    database[user_id - 1] = user_with_id

    return user_with_id


@app.delete(
    '/users/{user_id}', status_code=HTTPStatus.OK, response_model=UserPublic
)
def delete_user(user_id: int):
    if user_id < 1 or user_id > len(database):
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail='User not found.'
        )
    return database.pop(user_id - 1)
