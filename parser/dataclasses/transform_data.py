import numpy as np

from ..sensor_data            import SensorData
from scipy.spatial.transform import Rotation


class TransformData(SensorData):

    @property
    def translation(self) -> np.ndarray:
        return self.vector("field.transforms0.transform.translation")

    @property
    def rotation(self) -> Rotation:
        return self.quaternion("field.transforms0.transform.rotation")