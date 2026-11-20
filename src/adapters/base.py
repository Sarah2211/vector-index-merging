from abc import ABC, abstractmethod

class MethodAdapter(ABC):
    """Common interface. IDs returned by all methods must be original row IDs."""
    name: str

    @abstractmethod
    def build(self, *args, **kwargs):
        raise NotImplementedError

    @abstractmethod
    def search(self, queries, k):
        """Return (predicted_original_ids, elapsed_seconds)."""
        raise NotImplementedError

    def export_edges(self):
        raise NotImplementedError("This adapter has no validated graph-edge exporter")
