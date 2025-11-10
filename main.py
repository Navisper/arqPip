from abc import ABC, abstractmethod
from typing import Any, List

# Interfaz para los filtros
class Filter(ABC):
    @abstractmethod
    def process(self, data: Any) -> Any:
        pass

# Filtro concreto: Convertir a mayúsculas
class UpperCaseFilter(Filter):
    def process(self, data: str) -> str:
        print(f"UpperCaseFilter: Convirtiendo '{data}' a mayúsculas")
        return data.upper()

# Filtro concreto: Eliminar espacios
class RemoveSpacesFilter(Filter):
    def process(self, data: str) -> str:
        print(f"RemoveSpacesFilter: Eliminando espacios de '{data}'")
        return data.replace(" ", "")

# Filtro concreto: Añadir prefijo
class AddPrefixFilter(Filter):
    def __init__(self, prefix: str):
        self.prefix = prefix
    
    def process(self, data: str) -> str:
        print(f"AddPrefixFilter: Añadiendo prefijo '{self.prefix}' a '{data}'")
        return f"{self.prefix}{data}"

# Filtro concreto: Contar caracteres
class CountCharactersFilter(Filter):
    def process(self, data: str) -> dict:
        print(f"CountCharactersFilter: Contando caracteres de '{data}'")
        return {
            "original": data,
            "length": len(data),
            "character_count": len([c for c in data if c.isalpha()])
        }

# Pipeline que conecta los filtros
class Pipeline:
    def __init__(self):
        self.filters: List[Filter] = []
    
    def add_filter(self, filter: Filter) -> 'Pipeline':
        self.filters.append(filter)
        return self
    
    def execute(self, data: Any) -> Any:
        print(f"\nIniciando pipeline con dato: '{data}'")
        
        current_data = data
        for i, filter in enumerate(self.filters, 1):
            print(f"Paso {i}: {filter.__class__.__name__}")
            current_data = filter.process(current_data)
            print(f"   Resultado intermedio: {current_data}")
        
        print(f"Pipeline completado. Resultado final: {current_data}")
        return current_data

# Ejemplo de uso
def demo_pipe_filter():
    print("=" * 60)
    print("Prototipo: ARQUITECTURA PIPE AND FILTER")
    print("=" * 60)
    
    # Crear pipeline para procesamiento de texto
    text_pipeline = Pipeline()
    text_pipeline.add_filter(UpperCaseFilter()) \
    .add_filter(RemoveSpacesFilter()) \
    .add_filter(AddPrefixFilter("PROCESSED_"))
    
    # Procesar algunos textos
    test_texts = ["hello world", "pipe and filter", "python demo"]
    
    for text in test_texts:
        result = text_pipeline.execute(text)
        print(f"Texto original: '{text}' -> Resultado: '{result}'\n")
    
    print("-" * 60)
    print("Pipeline con cambio de tipo de dato:")
    print("-" * 60)
    
    # Pipeline que cambia el tipo de dato
    analysis_pipeline = Pipeline()
    analysis_pipeline.add_filter(UpperCaseFilter()) \
    .add_filter(RemoveSpacesFilter()) \
    .add_filter(CountCharactersFilter())
    
    result = analysis_pipeline.execute("test string")
    print(f"Análisis final: {result}")

if __name__ == "__main__":
    demo_pipe_filter()