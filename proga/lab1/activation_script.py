import sys
import requests
import importlib.abc
import importlib.util
from urllib.parse import urljoin
import os

class URLLoader(importlib.abc.SourceLoader):
    def __init__(self, url):
        self.url = url

    def get_filename(self, fullname):
        return os.path.basename(self.url)

    def get_data(self, path):
        try:
            response = requests.get(self.url, timeout=5)
            response.raise_for_status()  
            return response.content
        except requests.exceptions.RequestException as e:
            raise ImportError(f"Не удалось загрузить модуль с {self.url}: {e}") from e

class URLFinder(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path, target=None):
        if path is None:
            return None
            
        if isinstance(path, list) and path and path[0].startswith(('http://', 'https://')):
            base_url = path[0]
            if not base_url.endswith('/'):
                base_url += '/'
                
            module_url = urljoin(base_url, fullname + '.py')
            
            try:
                response = requests.head(module_url, timeout=3)
                if response.status_code == 200:
                    loader = URLLoader(module_url)
                    return importlib.util.spec_from_loader(
                        fullname, 
                        loader, 
                        origin=module_url
                    )
            except requests.exceptions.RequestException:
                pass
                
        return None

def url_hook(path):

    if path.startswith(('http://', 'https://')):
        return URLFinder()
    else:
        raise ImportError

sys.path_hooks.insert(0, url_hook)
sys.path_importer_cache.clear()

print("URL hook активирован! Готов к удаленному импорту.")