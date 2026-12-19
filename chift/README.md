
# Development

## A model is changed in chift

As models are kept in sync thanks to openapi, you need to regenerate `openapi.py` and make sure there is no link error in `models.py`.

We generate the models used in this SDK thanks to  [datamodel-code-generator](https://github.com/koxudaxi/datamodel-code-generator/)

```bash
PYTHONPATH=. datamodel-codegen --input ./openapi.json --output openapi.py --output-model-type pydantic_v2.BaseModel --custom-formatters chift_formatter --use-double-quotes --allow-extra-fields
```

you can also add a function in your zshrc (or equivalent) to make it easier. It reads `/openapi.json?internal=true`: the public spec leaves out the routes only Chift uses, and their models with them.

```bash
generate_openapi_models() {                                                                                                                                                                                                                                                                                       
local url=${1:-http://127.0.0.1:8000/openapi.json?internal=true}                                                                                                                                                                                                                                                              
curl -s "$url" | jq > openapi.json &&                                                                                                                                                                                                                                                                           
python3 -c "
import json
with open('openapi.json') as f:
    data = json.load(f)
if 'servers' in data:
    data['servers'] = [s for s in data['servers'] if '127.0.0.1' not in s.get('url', '') and 'localhost' not in s.get('url', '')]
    if not data['servers']:
        del data['servers']
with open('openapi.json', 'w') as f:
    json.dump(data, f, indent=2)
" &&
datamodel-codegen \                                                                                                                                                                                                                                                                                             
  --input ./openapi.json \                                                                                                                                                                                                                                                                                      
  --output openapi.py \                                                                                                                                                                                                                                                                                         
  --output-model-type pydantic_v2.BaseModel \                                                                                                                                                                                                                                                                   
  --use-double-quotes \                                                                                                                                                                                                                                                                                         
  --allow-extra-fields \                                                                                                                                                                                                                                                                                        
  --target-python-version 3.11 &&                                                                                                                                                                                                                                                                               
  python3 -c "import re; p='openapi.py'; c=open(p).read(); c=re.sub(r'\\bfrom datetime import date, datetime\\b', 'from datetime import date as Date\\nfrom datetime import datetime as DateTime', c); c=re.sub(r'(:\\s*(?:Optional\\[\\s*)?)datetime(?=\\s*(?:\\]\\s*)?(?:=|$))', r'\\1DateTime', c, flags=re.M);
c=re.sub(r'(:\\s*(?:Optional\\[\\s*)?)date(?=\\s*(?:\\]\\s*)?(?:=|$))', r'\\1Date', c, flags=re.M); open(p,'w').write(c)"                                                                                                                                                                                        
cd ..                                                                                                                                                                                                                                                                                                           
cd ..                                                                                                                                                                                                                                                                                                           
make fmt                                                                                                                                                                                                                                                                                                        
} 
```

After generating, check that no existing export was renamed (`git diff chift/openapi/openapi.py | grep "^-class"`). datamodel-codegen names inline enums `Type`, `Type1`, `Type2`... in the order it meets them, so a new inline enum can take the name of an existing one and break callers. Rename the new enum instead: `Type` is the cube enum (`cube`, `view`), `JournalRegulatoryTransmissionType` and `ObjectFieldType` are the renamed ones, and `tests/test_openapi_names.py` checks it.

Then, those models are mapped to the one used in the python SDK in ```models.py```


## A route is added in chift

If there is a new route, here are the needed changes:

- Generate the new model in `openapi.py` thanks to an update in `openapi.json` and `datamodel-codegen`
- Create the link to openapi models and models used in this SDK in `models.py`
- Add the model to the relevant folder in `/models`
- Add the relevant mixins (create, update, list, read,...)
- Add tests for the model in `/tests`


## A route is changed in chift

- Find the exising model under `/models` and update its definition

## Testing

When writing or updating tests, we mock all Chift client calls by replacing responses with fixtures. Adding a new model typically requires only to:

 - Write tests under the /tests directory (e.g., tests/test_<resource>.py), using pytest.

 - Add fixtures in tests/fixtures/<resource>.py, containing example JSON responses. Fixtures can be:

   - Real responses captured from the Chift backend.

   - Manually generated sample objects following the OpenAPI schema.

Decorate the test with @pytest.mark.mock_chift_response(...), passing the fixture constants in the order of client calls:
```python
from tests.fixtures import <resource> as fixtures

@pytest.mark.mock_chift_response(
    fixtures.<RESOURCE_CREATE>,
    fixtures.<RESOURCE_GET>
)
def test_<resource>(<resource>_consumer):
    # Create
    created = <resource>_consumer.<domain>.<Resource>.create(data)
    assert created.id

    # Retrieve
    fetched = <resource>_consumer.<domain>.<Resource>.get(str(created.id))
    assert fetched == created
```
- Run and verify that the test passes and no real HTTP calls are made.