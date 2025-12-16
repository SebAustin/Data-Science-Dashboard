from .base_component import BaseComponent
from fasthtml.common import Select, Label, Div, Option

class Dropdown(BaseComponent):


    def __init__(self, id="selector", name="entity-selection", label=""):
        self.id = id
        self.name = name
        self.label = label

    def build_component(self, entity_id, model):
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'dropdown-bug','hypothesisId':'F,I','location':'dropdown.py:12','message':'Dropdown.build_component entry','data':{'entity_id':str(entity_id),'entity_id_type':type(entity_id).__name__,'model_name':model.name},'timestamp':int(time.time()*1000)})+'\n')
        # endregion
        
        options = []
        for text, value in self.component_data(entity_id, model):
            is_selected = str(value) == str(entity_id)
            # region agent log
            import json, time
            with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
                f.write(json.dumps({'sessionId':'debug-session','runId':'dropdown-bug','hypothesisId':'F,I','location':'dropdown.py:15','message':'Option comparison','data':{'text':text,'value':str(value),'value_type':type(value).__name__,'entity_id':str(entity_id),'is_selected':is_selected},'timestamp':int(time.time()*1000)})+'\n')
            # endregion
            option = Option(text, value=value, selected="selected" if str(value) == str(entity_id) else "")
            options.append(option)


        dropdown_settings = {
            'name': self.name
            }
        
        # if model.name:
        #     dropdown_settings['disabled'] = 'disabled'

        selector = Select(
            *options,
            **dropdown_settings
            )
        
        return selector
    
    def outer_div(self, child):

        return Div(
            Label(self.label, _for=self.id),
            child,
            id=self.id,
        )
    