from pydantic import BaseModel, Field


class RootResponse(BaseModel):
    app: str = Field(examples=["Taal"])
    status: str = Field(examples=["running"])


class HealthResponse(BaseModel):
    status: str = Field(examples=["healthy"])


class StatusResponse(BaseModel):
    app: str = Field(examples=["Taal"])
    backend: str = Field(examples=["connected"])
    version: str = Field(examples=["0.1.0"])
    message: str = Field(examples=["Server is running successfully"])
