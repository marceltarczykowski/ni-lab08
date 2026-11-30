from src.models import Apartment
from src.manager import Manager
from src.models import Parameters
import pytest

def test_load_data():
    parameters = Parameters()
    manager = Manager(parameters)
    assert isinstance(manager.apartments, dict)
    assert isinstance(manager.tenants, dict)
    assert isinstance(manager.transfers, list)
    assert isinstance(manager.bills, list)

    for apartment_key, apartment in manager.apartments.items():
        assert isinstance(apartment, Apartment)
        assert apartment.key == apartment_key

def test_tenants_in_manager():
    parameters = Parameters()
    manager = Manager(parameters)
    assert len(manager.tenants) > 0
    names = [tenant.name for tenant in manager.tenants.values()]
    for tenant in ['Jan Nowak', 'Adam Kowalski', 'Ewa Adamska']:
        assert tenant in names

def test_if_tenants_have_valid_apartment_keys():
    parameters = Parameters()
    manager = Manager(parameters)
    assert manager.check_tenants_apartment_keys() == True

    manager.tenants['tenant-1'].apartment = 'invalid-key'
    assert manager.check_tenants_apartment_keys() == False

def test_load_additional_data():
    parameters = Parameters()
    manager = Manager(parameters)
    
    assert len(manager.apartment_events) == 0
    
    manager.load_additional_data()
    
    assert len(manager.apartment_events) > 0

def test_generate_apartment_events_report_nonexistent_apartment():
    parameters = Parameters()
    manager = Manager(parameters)
    manager.load_additional_data()
    
    with pytest.raises(ValueError, match="Apartment key does not exist"):
        manager.generate_apartment_events_report("NONEXISTENT_KEY")