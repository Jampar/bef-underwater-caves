import numpy as np

from ...sensor_data            import SensorData
from scipy.spatial.transform import Rotation


class DVLData(SensorData):

    @property
    def altitude(self) -> np.ndarray:
        return self.column("field.altitude")

    @property
    def beam_altitude(self) -> np.ndarray:
        return self.columns_of(*[f"field.altitudeBeam{i}" for i in range(4)])

    @property
    def bottom_velocity(self) -> np.ndarray:
        return self.columns_of(*[f"field.bottomVelocityBeam{i}" for i in range(4)])

    @property
    def velocity_instrument(self) -> np.ndarray:
        return self.columns_of("field.velocityInst0",
                               "field.velocityInst1",
                               "field.velocityInst2")

    @property
    def velocity_earth(self) -> np.ndarray:
        return self.columns_of("field.velocityEarth0",
                               "field.velocityEarth1",
                               "field.velocityEarth2")

    @property
    def attitude(self) -> np.ndarray:
        return self.columns_of("field.roll", 
                               "field.pitch", 
                               "field.heading")

    @property
    def temperature(self) -> np.ndarray:
        return self.column("field.temperature")

    @property
    def pressure(self) -> np.ndarray:
        return self.column("field.pressure")

    @property
    def sound_speed(self) -> np.ndarray:
        return self.column("field.soundSpeed")