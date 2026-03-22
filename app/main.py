from fastapi import FastAPI
from fastapi.responses import FileResponse
from db.database import engine
from db.tables import User, Product, Base
from routing.user import router as users_routing
from routing.product import router as products_routing
from routing.auth import router as login_routing

Base.metadata.create_all(engine)

app = FastAPI(openapi_url="/core/openapi.json", docs_url="/core/docs")

app.include_router(users_routing)
app.include_router(products_routing)
app.include_router(login_routing)





