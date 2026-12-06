from typing import List, Optional
from pydantic import BaseModel,Field


class DataPoint(BaseModel):
    label:str=Field(description='Category name , x-axis label or row identifier')
    value:float
    unit:Optional[str]=None


class ChartAnalysis(BaseModel):
    has_visual_data:bool
    title:Optional[str]=None
    chart_type:Optional[str]=None
    summary:str
    data_points:List[DataPoint] = Field(default_factory=list , 
                                        description='List of extracted numerical data points from the chart or table')