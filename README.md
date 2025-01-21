
# User Guide

## Installation

### Requirements
The simulation program requires Python 3.11 - 3.12.8 

### Installing
The root folder of the **project source code** will be referred to as **root/** 
```Commands``` are to be run within Terminal.

- Copy files: 
```clone```, ```fork``` or otherwise copy the project source code, and ```cd``` into its **root/**. 
- Install Environment: 
Install virtual environment by running  ```python -m venv .venv``` 
- Activate the Virtual Environment in accordance to your OS. 
On MacOS: ```source .venv/bin/activate``` 
- External Packages: 
Install the necessary external packages by running  ```pip install -r requirements.txt```  
- Optional: 
The main script is provided with a shebang; *#!.venv/bin/python*. **main.py** can be made directly executable by running 
```chmod +x main.py```


### How to run
To run the simulation:

- If not made executable: from **root/**, activate the virtual environment and run 
```python main.py``` 
- If executable: from **root/** run 
```./main.py```



## Run a simulation


In order to run a simulation, input settings are required.
Simulation settings are read from **.t**ml files placed within the **root/** tree. There are four ways to tell the program which ```.toml``` files to use. Within **root/**:


1. ```./main.py```
defaults to run the **input.toml** located in **root/**

2. ```./main.py -c <path_to_file>.toml``` or ```-config_file <path_to_file.toml>``` 
runs **<path_to_file>.toml**

3. ```./main.py -f <folder_path>``` or ```-folder <folder_path>``` 
runs all **.toml** files located within **root/folder_path**. 

4. ```./main.py -a``` or ```-find_all```


*NB! paths are relative and command line arguments above are mutually exclusive 

All command line options can be run with the optional flag ```-s``` or ```-save```. This will create a saved state of the mesh grid at $tEnd$, stored in **root/saved_states/<name_of_tomlfile>.txt**. 

The save option can also be invoked within the **.toml** configuration file. The **root/saved_states** will be created if non existent. Existing save files with the same filename will be overwritten by the latest save file.

### User configurations

The user can configure different parameters for the simulation.
All settings are optional, but may have constraints. If a parameter is not specified in a **.toml**, the program defaults to the values in the **Presets Class**. 

By default running ```./main.py``` will try to read **input.toml** within **root/**. If no **input.otml** is present, the program will revert to execute a **DEMONSTRATION**, producing a single plot of the default settings. 

If the user provide an input setting that is not of the accepted type, i.e $tStart = some\_string$, an ```AssertionError``` will be raised. 

*NB! User should select tStart, tEnd, and nSteps that satisfy the condition*

$\displaystyle \Delta t = \frac{tEnd - tStart}{nSteps} < 0.01$

### Outputs
Running a simulation will produce an output, either **.mp4** or **.png**, depending on user settings. Outputs will be stored in **root/output/name_of_toml>/<name_of_toml>.extension**. Folder tree will be created if non existent. 

*NB! Existing outputs with the same name will be overwritten by the latest output.* 

All executions of the program will create a logfile stored in **root/logfiles/<logName>.log**. Folder will be created if non existent. 

*NB! Logfiles with same name will be overwritten by the latest logfile.*

A console output of incidents ranked as 'warning' or higher will also be provided.
