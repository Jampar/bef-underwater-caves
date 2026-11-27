import numpy as np

from ..sensor_data            import SensorData


class SonarData(SensorData):

    @property
    def angles(self) -> np.ndarray:
        return self.angle_min
        
    @property
    def ranges(self) -> np.ndarray:
        return self.indexed("field.ranges")

    @property
    def intensities(self) -> np.ndarray:
        return self.indexed("field.intensities")

    @property
    def range_min(self) -> np.ndarray:
        return self.column("field.range_min")

    @property
    def range_max(self) -> np.ndarray:
        return self.column("field.range_max")

    @property
    def angle_min(self) -> np.ndarray:
        return self.column("field.angle_min")

    @property
    def angle_max(self) -> np.ndarray:
        return self.column("field.angle_max")

    @property
    def angle_increment(self) -> np.ndarray:
        return self.column("field.angle_increment")