from fasthtml.common import *
import matplotlib.pyplot as plt

# Import QueryBase, Employee, Team from employee_events
from employee_events import QueryBase, Employee, Team

# import the load_model function from the utils.py file
from utils import load_model

"""
Below, we import the parent classes
you will use for subclassing
"""
from base_components import (
    Dropdown,
    BaseComponent,
    Radio,
    MatplotlibViz,
    DataTable
    )

from combined_components import FormGroup, CombinedComponent


# Create a subclass of base_components/dropdown
# called `ReportDropdown`
class ReportDropdown(Dropdown):
    
    # Overwrite the build_component method
    # ensuring it has the same parameters
    # as the Report parent class's method
    def build_component(self, entity_id, model):
        #  Set the `label` attribute so it is set
        #  to the `name` attribute for the model
        self.label = model.name
        
        # Return the output from the
        # parent class's build_component method
        return super().build_component(entity_id, model)
    
    # Overwrite the `component_data` method
    # Ensure the method uses the same parameters
    # as the parent class method
    def component_data(self, entity_id, model):
        # Using the model argument
        # call the employee_events method
        # that returns the user-type's
        # names and ids
        return model.names()


# Create a subclass of base_components/BaseComponent
# called `Header`
class Header(BaseComponent):

    # Overwrite the `build_component` method
    # Ensure the method has the same parameters
    # as the parent class
    def build_component(self, entity_id, model):
        
        # Using the model argument for this method
        # return a fasthtml H1 objects
        # containing the model's name attribute
        return H1(model.name)
          

# Create a subclass of base_components/MatplotlibViz
# called `LineChart`
class LineChart(MatplotlibViz):
    
    # Overwrite the parent class's `visualization`
    # method. Use the same parameters as the parent
    def visualization(self, asset_id, model):
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'post-fix','hypothesisId':'A,C','location':'dashboard.py:73','message':'LineChart.visualization entry','data':{'asset_id':asset_id,'model_name':model.name},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
    

        # Pass the `asset_id` argument to
        # the model's `event_counts` method to
        # receive the x (Day) and y (event count)
        df = model.event_counts(asset_id)
        
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'post-fix','hypothesisId':'A,C','location':'dashboard.py:79','message':'After event_counts query','data':{'df_shape':list(df.shape) if hasattr(df,'shape') else None,'df_empty':df.empty if hasattr(df,'empty') else None,'df_columns':list(df.columns) if hasattr(df,'columns') else None},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        
        # Use the pandas .fillna method to fill nulls with 0
        df = df.fillna(0)
        
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'post-fix','hypothesisId':'C','location':'dashboard.py:86','message':'Before set_index','data':{'df_columns':list(df.columns),'has_event_date':'event_date' in df.columns},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        
        # User the pandas .set_index method to set
        # the date column as the index
        df = df.set_index('event_date')
        
        # Sort the index
        df = df.sort_index()
        
        # Use the .cumsum method to change the data
        # in the dataframe to cumulative counts
        df = df.cumsum()
        
        
        # Set the dataframe columns to the list
        # ['Positive', 'Negative']
        df.columns = ['Positive', 'Negative']
        
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'post-fix','hypothesisId':'C','location':'dashboard.py:107','message':'Before plot','data':{'df_shape':list(df.shape),'df_empty':df.empty},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        
        # Initialize a pandas subplot
        # and assign the figure and axis
        # to variables
        fig, ax = plt.subplots()
        
        # Handle empty DataFrame - show message instead of plotting
        if df.empty:
            ax.text(0.5, 0.5, 'No performance data available', 
                   ha='center', va='center', fontsize=14, color='black')
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')
        else:
            # call the .plot method for the
            # cumulative counts dataframe
            df.plot(ax=ax)
        
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'post-fix','hypothesisId':'C','location':'dashboard.py:120','message':'After plot','data':{'handled_empty':df.empty},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        
        # pass the axis variable
        # to the `.set_axis_styling`
        # method
        # Use keyword arguments to set 
        # the border color and font color to black. 
        # Reference the base_components/matplotlib_viz file 
        # to inspect the supported keyword arguments
        self.set_axis_styling(ax, bordercolor='black', fontcolor='black')
        
        # Set title and labels for x and y axis
        ax.set_title('Cumulative Performance Events')
        ax.set_xlabel('Date')
        ax.set_ylabel('Event Count')


# Create a subclass of base_components/MatplotlibViz
# called `BarChart`
class BarChart(MatplotlibViz):

    # Create a `predictor` class attribute
    # assign the attribute to the output
    # of the `load_model` utils function
    predictor = load_model()

    # Overwrite the parent class `visualization` method
    # Use the same parameters as the parent
    def visualization(self, asset_id, model):
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'post-fix','hypothesisId':'B','location':'dashboard.py:135','message':'BarChart.visualization entry','data':{'asset_id':asset_id,'model_name':model.name},'timestamp':int(time.time()*1000)})+'\n')
        # endregion

        # Using the model and asset_id arguments
        # pass the `asset_id` to the `.model_data` method
        # to receive the data that can be passed to the machine
        # learning model
        data = model.model_data(asset_id)
        
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'post-fix','hypothesisId':'B','location':'dashboard.py:141','message':'After model_data query','data':{'data_shape':list(data.shape) if hasattr(data,'shape') else None,'data_empty':data.empty if hasattr(data,'empty') else None,'data_columns':list(data.columns) if hasattr(data,'columns') else None},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        
        # Initialize a matplotlib subplot
        fig, ax = plt.subplots()
        
        # Handle empty data - show message instead of predicting
        if data.empty:
            ax.text(0.5, 0.5, 'No data for prediction', 
                   ha='center', va='center', fontsize=14, color='black')
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')
            # region agent log
            import json, time
            with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
                f.write(json.dumps({'sessionId':'debug-session','runId':'post-fix','hypothesisId':'B','location':'dashboard.py:155','message':'Empty data - showing message','data':{},'timestamp':int(time.time()*1000)})+'\n')
            # endregion
            return
        
        # Using the predictor class attribute
        # pass the data to the `predict_proba` method
        predictions = self.predictor.predict_proba(data)
        
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'post-fix','hypothesisId':'B','location':'dashboard.py:145','message':'After predict_proba','data':{'predictions_shape':list(predictions.shape) if hasattr(predictions,'shape') else None},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        
        # Index the second column of predict_proba output
        # The shape should be (<number of records>, 1)
        proba = predictions[:, 1]
        
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'post-fix','hypothesisId':'B','location':'dashboard.py:150','message':'After indexing proba','data':{'proba_shape':list(proba.shape) if hasattr(proba,'shape') else None,'proba_len':len(proba) if hasattr(proba,'__len__') else None},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        
        
        # Below, create a `pred` variable set to
        # the number we want to visualize
        #
        # If the model's name attribute is "team"
        # We want to visualize the mean of the predict_proba output
        if model.name == "team":
            pred = proba.mean()
            # region agent log
            import json, time
            with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
                f.write(json.dumps({'sessionId':'debug-session','runId':'post-fix','hypothesisId':'B','location':'dashboard.py:158','message':'Team branch - calculated mean','data':{'pred':float(pred) if pred is not None else None},'timestamp':int(time.time()*1000)})+'\n')
            # endregion
            
        # Otherwise set `pred` to the first value
        # of the predict_proba output
        else:
            pred = proba[0]
        
        # Create the bar chart
        ax.barh([''], [pred])
        ax.set_xlim(0, 1)
        ax.set_title('Predicted Recruitment Risk', fontsize=20)
        
        # pass the axis variable
        # to the `.set_axis_styling`
        # method
        self.set_axis_styling(ax, bordercolor='black', fontcolor='black')
 
# Create a subclass of combined_components/CombinedComponent
# called Visualizations       
class Visualizations(CombinedComponent):

    # Set the `children`
    # class attribute to a list
    # containing an initialized
    # instance of `LineChart` and `BarChart`
    children = [LineChart(), BarChart()]

    # Leave this line unchanged
    outer_div_type = Div(cls='grid')
            
# Create a subclass of base_components/DataTable
# called `NotesTable`
class NotesTable(DataTable):

    # Overwrite the `component_data` method
    # using the same parameters as the parent class
    def component_data(self, entity_id, model):
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'post-fix','hypothesisId':'D','location':'dashboard.py:197','message':'NotesTable.component_data entry','data':{'entity_id':entity_id,'model_name':model.name},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        
        # Using the model and entity_id arguments
        # pass the entity_id to the model's .notes 
        # method. Return the output
        result = model.notes(entity_id)
        
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'post-fix','hypothesisId':'D','location':'dashboard.py:202','message':'After notes query','data':{'result_shape':list(result.shape) if hasattr(result,'shape') else None,'result_empty':result.empty if hasattr(result,'empty') else None},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        
        return result
    

class DashboardFilters(FormGroup):

    id = "top-filters"
    action = "/update_data"
    method="POST"

    children = [
        Radio(
            values=["Employee", "Team"],
            name='profile_type',
            hx_get='/update_dropdown',
            hx_target='#selector'
            ),
        ReportDropdown(
            id="selector",
            name="user-selection")
        ]
    
    def call_children(self, userid, model):
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'dropdown-bug','hypothesisId':'G,H','location':'dashboard.py:205','message':'DashboardFilters.call_children','data':{'userid':str(userid),'model_name':model.name},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        return super().call_children(userid, model)
    
# Create a subclass of CombinedComponents
# called `Report`
class Report(CombinedComponent):

    # Set the `children`
    # class attribute to a list
    # containing initialized instances 
    # of the header, dashboard filters,
    # data visualizations, and notes table
    children = [Header(), DashboardFilters(), Visualizations(), NotesTable()]

# Initialize a fasthtml app 
app, rt = fast_app(hdrs=(Link(rel='stylesheet', href='../assets/report.css'),))

# Initialize the `Report` class
report = Report()


# Create a route for a get request
# Set the route's path to the root
@rt('/')
def get():

    # Call the initialized report
    # pass the integer 1 and an instance
    # of the Employee class as arguments
    # Return the result
    return report(1, Employee())

# Create a route for a get request
# Set the route's path to receive a request
# for an employee ID so `/employee/2`
# will return the page for the employee with
# an ID of `2`. 
# parameterize the employee ID 
# to a string datatype
@rt('/employee/{id:str}')
def get(id: str):
    # region agent log
    import json, time
    with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
        f.write(json.dumps({'sessionId':'debug-session','runId':'dropdown-bug','hypothesisId':'G,H','location':'dashboard.py:347','message':'Route entry /employee/{id}','data':{'id':id,'id_type':str(type(id).__name__)},'timestamp':int(time.time()*1000)})+'\n')
    # endregion

    # Call the initialized report
    # pass the ID and an instance
    # of the Employee SQL class as arguments
    # Return the result
    return report(id, Employee())

# Create a route for a get request
# Set the route's path to receive a request
# for a team ID so `/team/2`
# will return the page for the team with
# an ID of `2`. 
# parameterize the team ID 
# to a string datatype
@rt('/team/{id:str}')
def get(id: str):
    # region agent log
    import json, time
    with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
        f.write(json.dumps({'sessionId':'debug-session','runId':'post-fix','hypothesisId':'E','location':'dashboard.py:276','message':'Route entry /team/{id}','data':{'id':id,'id_type':str(type(id).__name__)},'timestamp':int(time.time()*1000)})+'\n')
    # endregion

    # Call the initialized report
    # pass the id and an instance
    # of the Team SQL class as arguments
    # Return the result
    return report(id, Team())


# Keep the below code unchanged!
@rt('/update_dropdown')
def get(r):
    # region agent log
    import json, time
    with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
        f.write(json.dumps({'sessionId':'debug-session','runId':'update-dropdown','hypothesisId':'J','location':'dashboard.py:396','message':'update_dropdown entry','data':{'profile_type':r.query_params.get('profile_type')},'timestamp':int(time.time()*1000)})+'\n')
    # endregion
    dropdown = DashboardFilters.children[1]
    print('PARAM', r.query_params['profile_type'])
    if r.query_params['profile_type'] == 'Team':
        # Get first team ID from the list
        team_model = Team()
        first_team_id = team_model.names()[0][1] if team_model.names() else 1
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'update-dropdown','hypothesisId':'J','location':'dashboard.py:404','message':'Returning Team dropdown','data':{'first_team_id':first_team_id,'first_team_id_type':str(type(first_team_id).__name__)},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        return dropdown(first_team_id, team_model)
    elif r.query_params['profile_type'] == 'Employee':
        # Get first employee ID from the list
        employee_model = Employee()
        first_employee_id = employee_model.names()[0][1] if employee_model.names() else 1
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'update-dropdown','hypothesisId':'J','location':'dashboard.py:409','message':'Returning Employee dropdown','data':{'first_employee_id':first_employee_id,'first_employee_id_type':str(type(first_employee_id).__name__)},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        return dropdown(first_employee_id, employee_model)


@rt('/update_data')
async def post(r):
    from fasthtml.common import RedirectResponse
    data = await r.form()
    # region agent log
    import json, time
    with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
        f.write(json.dumps({'sessionId':'debug-session','runId':'dropdown-bug','hypothesisId':'G,H','location':'dashboard.py:409','message':'Form submission /update_data','data':{'form_data':dict(data._dict)},'timestamp':int(time.time()*1000)})+'\n')
    # endregion
    profile_type = data._dict['profile_type']
    id = data._dict['user-selection']
    
    # Validate that the ID exists for the selected profile type
    if profile_type == 'Employee':
        employee_model = Employee()
        valid_ids = [str(emp_id) for _, emp_id in employee_model.names()]
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'validation','hypothesisId':'K','location':'dashboard.py:443','message':'Employee validation','data':{'id':id,'valid_ids':valid_ids,'is_valid':id in valid_ids},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        if id not in valid_ids:
            # ID invalid for employee, redirect to first employee
            id = valid_ids[0] if valid_ids else '1'
        return RedirectResponse(f"/employee/{id}", status_code=303)
    elif profile_type == 'Team':
        team_model = Team()
        valid_ids = [str(team_id) for _, team_id in team_model.names()]
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'validation','hypothesisId':'K','location':'dashboard.py:459','message':'Team validation','data':{'id':id,'valid_ids':valid_ids,'is_valid':id in valid_ids},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        if id not in valid_ids:
            # ID invalid for team, redirect to first team
            id = valid_ids[0] if valid_ids else '1'
        return RedirectResponse(f"/team/{id}", status_code=303)
    


serve()
