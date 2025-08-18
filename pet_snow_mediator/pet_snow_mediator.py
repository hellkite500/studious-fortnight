from bmi_sdk import UnknownBMIVariable
from bmi_sdk.bmi_grid import Grid, GridType
from bmi_sdk.bmi_minimal import Bmi_Minimal
from bmi_sdk.bmi_time import BmiTime

from typing import Tuple, List
from numpy import ndarray
import numpy as np

class PetSnowMediator(Bmi_Minimal):
    """
    A mediator class for the Pet Snow model, inheriting from Bmi_Minimal.
    """

    def __init__(self):
        super(PetSnowMediator, self).__init__()
        # Grid 0 is a 0 dimension "grid" for scalars
        self.grid_0: Grid = Grid(0, 0, GridType.scalar)
        self.input_names: Tuple[str,...] = ("pet", "snow_depth", "evaportranspiration",)
        self.output_names: Tuple[str] = ("pet",)
        # all inputs and outputs map to scalar grid
        self.grid_map = {k: self.grid_0 for k in self.input_names + self.output_names}
        self._grids: List[Grid] = [self.grid_0]

        # FIXME set correct units...
        self.units = {k: "m/s" for k in self.input_names + self.output_names}
        self.pet = np.zeros((), dtype=np.float64)  # scalar
        self.snow_depth = np.zeros((), dtype=np.float64)  # scalar
        self.evaportranspiration = np.zeros((), dtype=np.float64)  # scalar

        self._values = {
            "pet": self.pet,
            "snow_depth": self.snow_depth,
            "evaportranspiration": self.evaportranspiration,
        }

        self.time = BmiTime() # default time implementation

    def initialize(self, config_file: str):
        """_summary_

        Args:
            config (str): _description_
        """
        # TODO can use config to dynamically set input/output names, but may not be
        # worth the squeeze.
        # For now, initializization is covered by constructor...
        pass

    def update(self):
        """
        Determine which is the most appropriate value for PET based on presense of snow
        """
        if self.snow_depth[()] > 0:
            self.pet[()] = self.evaportranspiration[()]
        # otherwise, leave pet unchanged

    def finalize(self):
        """Clean up any internal resources of the model"""
        pass

    def get_input_item_count(self) -> int:
        """Number of model input variables

        Returns:
            int: number of input variables
        """
        return len(self.input_names)

    def get_input_var_names(self) -> Tuple[str, ...]: # type: ignore
        """The names of each input variables

        Returns:
            tuple[str, ...]: iterable tuple of input variable names
        """
        return self.input_names

    def get_output_item_count(self) -> int:
        """Number of model output variables

        Returns:
            int: number of output variables
        """
        return len(self.output_names)

    def get_output_var_names(self) -> Tuple[str, ...]: # type: ignore
        """The names of each output variable

        Returns:
            tuple[str, ...]: iterable tuple of output variable names
        """
        return self.output_names

    # BMI Variable Query
    def get_value_ptr(self, name: str) -> ndarray:
        """Get a pointer to the data array for a given variable"""
        return self._values[name]
        # np_array = self._values[name]
        # shape = np_array.shape
        # try:
        #     # see if raveling is possible without a copy
        #     np_array.shape = (-1,)
        #     # reset original shape
        #     np_array.shape = shape
        # except ValueError as e:
        #     raise RuntimeError(
        #         "Cannot flatten array without copying -- " + str(e).split(": ")[-1]
        #     )
        # return np_array.ravel()

    def get_value_at_indices(self, name: str, dest: ndarray, inds: ndarray) -> ndarray:
        # This must copy into dest!!!
        assert dest.shape[0] >= inds.shape[0], "dest smaller than indices"
        assert dest.shape[0] == 1, "dest must be a scalar"
        assert inds.shape[0] == 1, "inds must be a scalar"
        assert inds[0] == 0, "inds must be 0 for scalar variable"
        dest[0] = self._values[name]
        return dest

    def set_value(self, name: str, src: ndarray) -> None:
        print("Setting value for", name, "to", src[0])
        self._values[name][()] = src[0]

    # BMI Variable Information Functions
    def get_var_grid(self, name: str) -> int:
        """Get the grid identiferier associated with a given variable

        Args:
            name (str): name of the variable

        Raises:
            UnknownBMIVariable: name is not recognized, grid unknown

        Returns:
            int: grid identifier associated with @p name
        """
        if name in (self.input_names + self.output_names):
            return 0  # should these be on a grid???

        raise (UnknownBMIVariable(f"No known variable in BMI model: {name}"))

    def get_var_itemsize(self, name: str) -> int:
        """Size, in bytes, of a single element of the variable name

        Args:
            name (str): variable name

        Returns:
            int: number of bytes representing a single variable of @p name
        """
        return self.get_value_ptr(name).itemsize

    def get_var_nbytes(self, name: str) -> int:
        """_summary_

        Args:
            name (str): Name of variable.

        Returns:
            int: Size of data array in bytes.
        """
        return self.get_value_ptr(name).nbytes

    def get_var_units(self, name: str) -> str:
        return self.units[name]

    def get_var_type(self, name: str) -> str:
        """Data type of variable.

        Args:
            name (str): Name of variable.

        Returns:
            str: Data type.
        """
        return str(self.get_value_ptr(name).dtype)

    def get_time_units(self) -> str:
        """Get the time units of the model.

        Returns:
            str: Time units.
        """
        return self.time.units

    def get_start_time(self) -> float:
        """Get the start time of the model.

        Returns:
            float: Start time in seconds.
        """
        return self.time.start_time
    
    def get_end_time(self) -> float:
        """Get the end time of the model.

        Returns:
            float: End time in seconds.
        """
        return self.time.end_time

    def get_current_time(self) -> float:
        """Get the current time of the model.

        Returns:
            float: Current time in seconds.
        """
        return self.time.current_time

    def get_time_step(self) -> float:
        """Get the time step of the model.

        Returns:
            float: Time step in seconds.
        """
        return self.time.time_step

if __name__ == "__main__":
    # This block can be used for testing or running the mediator directly.
    mediator = PetSnowMediator()
    print("PetSnowMediator instance created:", mediator)



