## PetSnowMediator

A simple mediator module which uses the presense of Snow to determine whether PET should be set to EvapoTranspiration or left as PET.

## Using with ngen

In your ngen venv, `pip install` this package, then include this as a formulation in a multi-formulation containing both Noah-OWP-Modular and PET modules.

Make sure this comes before the CFE or other module consuming PET.

```json
{
    "name": "bmi_python",
    "params":{
        "python_type": "pet_snow_mediator.PetSnowMediator",
        "model_type_name": "PetSnowMediator",
        "init_config": "/dev/null",
        "allow_exceed_end_time": true,
        "main_output_variable": "pet",
        "variables_names_map": {
            "snow_depth": "QINSUR",
            "water_potential_evaporation_flux" : "pet",
            "evaportranspiration" : "EVAPOTRANS"
        }
    }
}
```