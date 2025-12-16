from .base_component import BaseComponent
from fasthtml.common import Input, Label, Div

class Radio(BaseComponent):

    def __init__(self, values, name, hx_get="", hx_target="", selected=""):
        self.values = values
        self.name = name
        self.hx_get=hx_get
        self.hx_target=hx_target
        self.selected=selected


    def build_component(self, entity_id, model):
        # region agent log
        import json, time
        with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
            f.write(json.dumps({'sessionId':'debug-session','runId':'dropdown-bug','hypothesisId':'G,H','location':'radio.py:14','message':'Radio.build_component entry','data':{'entity_id':str(entity_id),'model_name':model.name,'model_name_title':model.name.title()},'timestamp':int(time.time()*1000)})+'\n')
        # endregion

        children = []
        for value in self.values:
            is_checked = value==model.name.title()
            # region agent log
            import json, time
            with open('/Users/shenry/Downloads/dsnd-dashboard-project-main/.cursor/debug.log', 'a') as f:
                f.write(json.dumps({'sessionId':'debug-session','runId':'dropdown-bug','hypothesisId':'G,H','location':'radio.py:18','message':'Radio option','data':{'value':value,'is_checked':is_checked},'timestamp':int(time.time()*1000)})+'\n')
            # endregion
            input_child = Input(type="radio", id=value.lower(), name=self.name, value=value, hx_get=self.hx_get, hx_target=self.hx_target, checked="checked" if value==model.name.title() else "")
            label_child = Label(value, _for=value.lower())
            children.append(input_child)
            children.append(label_child)

        return children
    
    def outer_div(self, component):
        return Div(
            *component
        )