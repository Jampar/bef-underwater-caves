import numpy as np

from ..sensor_data import SensorData


class DepthData(SensorData):

    @property
    def depth(self) -> np.ndarray:
        return self.column("field.depth")