from pydantic import BaseModel, Field, HttpUrl, ConfigDict


class ListingAvailability(BaseModel):
    online: str | None = None
    stores: str | None = None


class Product(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    id: str = Field(min_length=1)
    gtin: str | None = None

    name: str = Field(min_length=1)
    brand: str | None = None
    category: str | None = None

    url: HttpUrl

    price: float | None = Field(default=None, ge=0)

    currency: str | None = Field(
        default=None,
        pattern=r"^[A-Z]{3}$"
    )

    availability: str | None = None
    condition: str | None = None

    description: str | None = None

    specifications: dict[str, str] = Field(
        default_factory=dict
    )

    listing_availability: ListingAvailability | None = None
