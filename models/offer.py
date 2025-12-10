from typing import List, Optional, Dict
from pydantic import BaseModel


class Category(BaseModel):
    name: Optional[str]


class TargetMerchant(BaseModel):
    id: int
    name: str
    image: str
    category: Category
    website: Optional[str]
    returnPeriod: Optional[str]


class SpecificReward(BaseModel):
    count: int
    rewardValue: float
    maximumRewardValue: float


class Offer(BaseModel):
    id: int
    offerType: str
    offerQualification: List[str]
    currency: str
    eligibleSegments: List[str]
    targetLevel: str
    targetCategories: Dict[str, dict]
    targetMerchants: List[TargetMerchant]

    minimumSpend: float
    rewardEveryTransaction: bool
    rewardFrequency: str
    repeatFrequency: str
    minimumTransactions: int
    customerRedemptionLimit: int

    spendTargetType: Optional[str]
    targetSpendValue: float
    spendTransactionTargetType: Optional[str]
    targetTransactionCount: int
    spendRewardLimit: int
    spendTxCountRewardLimit: int
    spendRepeatFrequency: Optional[str]

    redemptionMechanism: Optional[str]
    codeApplicability: Optional[str]
    showSaveRewardLimit: bool

    rewardType: str
    rewardValue: float
    maximumRewardValue: float
    rewardPointsPerAmount: float
    rewardCriteria: str
    rewardScheme: str

    specificTxFrequency: Optional[str]
    specificRewards: List[SpecificReward]

    validFrom: Optional[str]
    validFromUTC: Optional[str]
    validTo: Optional[str]
    validToUTC: Optional[str]
    published: Optional[str]

    eligibleDays: List[str]
    salesChannel: str
    timezone: str

    activationRequired: bool
    activationStatus: Optional[str]
    activationExpiry: Optional[str]
    remainingActivations: int

    countries: List[str]
    countryNames: List[str]
    cardProductTypes: List[str]

    tags: List[str]
    remarks: Optional[str]
    trackingUrl: Optional[str]
    couponCode: Optional[str]
    promoURL: Optional[str]

    defaultLanguageCode: str
    defaultLanguageLabel: str
    defaultLanguageNative: str

    language: str
    title: str
    description: str
    termsAndConditions: str
    tncURL: Optional[str]
    tncText: Optional[str]

    images: List[str]
    offerLogo: Optional[str]

    fundingModel: Optional[str]
    budget: float
    balanceBudget: float
    redemptionLimit: int
    redemptionsRemaining: int
    totalRedemptions: int


class OfferResponse(BaseModel):
    offers: List[Offer]
    totalCount: int
    pageCount: int
    limit: int
    page: int
