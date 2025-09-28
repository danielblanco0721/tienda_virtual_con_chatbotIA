# This files contains your custom actions which can be used to run
# custom Python code.
#
# See this guide on how to implement these action:
# https://rasa.com/docs/rasa/custom-actions


# This is a simple example for a custom action which utters "Hello World!"

# from typing import Any, Text, Dict, List
#
# from rasa_sdk import Action, Tracker
# from rasa_sdk.executor import CollectingDispatcher
#
#
# class ActionHelloWorld(Action):
#
#     def name(self) -> Text:
#         return "action_hello_world"
#
#     def run(self, dispatcher: CollectingDispatcher,
#             tracker: Tracker,
#             domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
#
#         dispatcher.utter_message(text="Hello World!")
#
#         return []


from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet  # ¡Falta esta importación!

class ActionGuardarNombre(Action):
    def name(self) -> Text:
        return "action_guardar_nombre"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        print("🎯 ACTION_GUARDAR_NOMBRE EJECUTADA")
        
        # DEBUG: Ver qué hay en el mensaje
        texto = tracker.latest_message.get('text', '')
        entities = tracker.latest_message.get('entities', [])
        
        print(f"🔍 Texto: {texto}")
        print(f"🔍 Entidades: {entities}")
        
        # Buscar entidad 'nombre'
        nombre = None
        for entity in entities:
            if entity['entity'] == 'nombre':
                nombre = entity['value']
                break
        
        if nombre:
            print(f"✅ Nombre de entidad: {nombre}")
            dispatcher.utter_message(text=f"¡Perfecto {nombre}!")
            return [SlotSet("nombre_cliente", nombre)]
        else:
            # Extraer manualmente
            if 'mi nombre es' in texto.lower():
                nombre = texto.split('mi nombre es')[-1].strip().title()
            elif 'me llamo' in texto.lower():
                nombre = texto.split('me llamo')[-1].strip().title()
            else:
                nombre = texto.strip().title()
            
            print(f"⚠️ Nombre extraído manualmente: {nombre}")
            dispatcher.utter_message(text=f"¡Perfecto {nombre}! (Extraído del texto)")
            return [SlotSet("nombre_cliente", nombre)]
        
        
        
class ActionDebugSlot(Action):
    def name(self) -> Text:
        return "action_debug_slot"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        nombre_actual = tracker.get_slot("nombre_cliente")
        dispatcher.utter_message(text=f"🔍 DEBUG: Slot 'nombre_cliente' = {nombre_actual}")
        return []