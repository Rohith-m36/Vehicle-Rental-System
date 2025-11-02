import streamlit as st
from abc import ABC, abstractmethod
from typing import List

# -------------------------------------------------------
# 🚘 Core Classes (same logic as your CLI version)
# -------------------------------------------------------
class Vehicle(ABC):
    def __init__(self, vehicle_id: str, brand: str, model: str, daily_rate: float):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.model = model
        self.daily_rate = daily_rate
        self._is_available = True

    def rent(self):
        if self._is_available:
            self._is_available = False
            return True
        return False

    def return_vehicle(self):
        self._is_available = True

    def is_available(self):
        return self._is_available

    @abstractmethod
    def calculate_rent(self, days: int) -> float:
        pass

    def details(self) -> dict:
        return {
            "ID": self.vehicle_id,
            "Brand": self.brand,
            "Model": self.model,
            "Daily Rate": self.daily_rate,
            "Available": self._is_available,
        }


class Car(Vehicle):
    def __init__(self, vehicle_id, brand, model, daily_rate, seating_capacity):
        super().__init__(vehicle_id, brand, model, daily_rate)
        self.seating_capacity = seating_capacity

    def calculate_rent(self, days: int) -> float:
        return self.daily_rate * days + 500  # insurance


class Bike(Vehicle):
    def __init__(self, vehicle_id, brand, model, daily_rate, engine_capacity):
        super().__init__(vehicle_id, brand, model, daily_rate)
        self.engine_capacity = engine_capacity

    def calculate_rent(self, days: int) -> float:
        return self.daily_rate * days


class Truck(Vehicle):
    def __init__(self, vehicle_id, brand, model, daily_rate, load_capacity):
        super().__init__(vehicle_id, brand, model, daily_rate)
        self.load_capacity = load_capacity

    def calculate_rent(self, days: int) -> float:
        return self.daily_rate * days + 1000  # heavy vehicle tax


# -------------------------------------------------------
# 👤 Customer (simple tracking in session)
# -------------------------------------------------------
class Customer:
    def __init__(self, name: str, license_no: str):
        self.name = name
        self.license_no = license_no
        self.rented_vehicle_id = None


# -------------------------------------------------------
# 🏢 Helper functions for session state
# -------------------------------------------------------
def init_session_state():
    if "vehicles" not in st.session_state:
        st.session_state.vehicles: List[Vehicle] = []
        # preload 
        st.session_state.vehicles.append(Car("C101", "Toyota", "Innova", 2000, 7))
        st.session_state.vehicles.append(Bike("B201", "Yamaha", "MT-15", 700, "155cc"))
        st.session_state.vehicles.append(Truck("T301", "Tata", "Ultra", 4000, "10 Tons"))

    if "customers" not in st.session_state:
        st.session_state.customers: List[Customer] = []



def find_vehicle(vehicle_id: str):
    for v in st.session_state.vehicles:
        if v.vehicle_id == vehicle_id:
            return v
    return None


def add_vehicle_to_fleet(v: Vehicle):
    if find_vehicle(v.vehicle_id) is None:
        st.session_state.vehicles.append(v)
        st.success(f"Vehicle {v.vehicle_id} added to fleet.")
    else:
        st.error("Vehicle ID already exists in fleet.")


# -------------------------------------------------------
# 🧾 UI Helpers
# -------------------------------------------------------

def vehicle_card(v: Vehicle):
    st.write(f"**{v.vehicle_id} — {v.brand} {v.model}**")
    st.write(f"Daily Rate: ₹{v.daily_rate}")
    if isinstance(v, Car):
        st.write(f"Type: Car | Seats: {v.seating_capacity}")
    elif isinstance(v, Bike):
        st.write(f"Type: Bike | Engine: {v.engine_capacity}")
    elif isinstance(v, Truck):
        st.write(f"Type: Truck | Load: {v.load_capacity}")
    st.write("Available ✅" if v.is_available() else "Rented ❌")


# -------------------------------------------------------
# 🧠 Main Streamlit App
# -------------------------------------------------------

def main():
    st.set_page_config(page_title="Vehicle Rental System", layout="wide")
    init_session_state()

    st.title("🚗 Python Vehicle Rentals")
    st.markdown("Small demo app — manage fleet, rent & return vehicles with a nice UI.")

    # Sidebar — quick actions
    with st.sidebar:
        st.header("Quick Actions")
        if st.button("Show Fleet (Console)"):
            for vv in st.session_state.vehicles:
                st.write(vv.details())

        st.markdown("---")
        st.header("Add Vehicle")
        with st.form("add_vehicle_form"):
            vtype = st.selectbox("Vehicle Type", ["Car", "Bike", "Truck"])
            vid = st.text_input("Vehicle ID")
            brand = st.text_input("Brand")
            model = st.text_input("Model")
            rate = st.number_input("Daily Rate (₹)", min_value=0.0, value=1000.0, step=100.0)
            extra = st.text_input("Extra (seats/engine/load)")
            submitted = st.form_submit_button("Add Vehicle")
            if submitted:
                if not vid or not brand or not model:
                    st.error("Please fill ID, brand and model")
                else:
                    if vtype == "Car":
                        add_vehicle_to_fleet(Car(vid, brand, model, rate, extra or "4"))
                    elif vtype == "Bike":
                        add_vehicle_to_fleet(Bike(vid, brand, model, rate, extra or "150cc"))
                    else:
                        add_vehicle_to_fleet(Truck(vid, brand, model, rate, extra or "1 Ton"))

    # Tabs for main content
    tab1, tab2, tab3, tab4 = st.tabs(["Available Vehicles", "Rent a Vehicle", "Return a Vehicle", "Fleet Management"])

    # ---------------- Available Vehicles ----------------
    with tab1:
        st.subheader("Available Vehicles")
        cols = st.columns(3)
        available = [v for v in st.session_state.vehicles if v.is_available()]
        if not available:
            st.info("No vehicles available right now.")
        else:
            for i, v in enumerate(available):
                with cols[i % 3]:
                    st.card = st.container()
                    vehicle_card(v)
                    if st.button("View Details", key=f"view_{v.vehicle_id}"):
                        st.modal = st.container()
                        st.write(v.details())

    # ---------------- Rent a Vehicle ----------------
    with tab2:
        st.subheader("Rent a Vehicle")
        with st.form("rent_form"):
            customer_name = st.text_input("Customer Name")
            license_no = st.text_input("License Number")
            vehicle_id = st.selectbox("Select Vehicle ID", [v.vehicle_id for v in st.session_state.vehicles if v.is_available()])
            days = st.number_input("Days to Rent", min_value=1, value=1)
            rent_submit = st.form_submit_button("Rent Vehicle")
            if rent_submit:
                if not customer_name or not license_no or not vehicle_id:
                    st.error("Fill all fields to rent.")
                else:
                    vehicle = find_vehicle(vehicle_id)
                    if vehicle and vehicle.is_available():
                        cust = Customer(customer_name, license_no)
                        st.session_state.customers.append(cust)
                        success = vehicle.rent()
                        if success:
                            cust.rented_vehicle_id = vehicle.vehicle_id
                            total = vehicle.calculate_rent(days)
                            st.success(f"{customer_name} rented {vehicle.brand} {vehicle.model} for {days} days. Total: ₹{total}")
                        else:
                            st.error("Vehicle became unavailable.")
                    else:
                        st.error("Selected vehicle is not available.")

    # ---------------- Return a Vehicle ----------------
    with tab3:
        st.subheader("Return a Vehicle")
        rented = [v for v in st.session_state.vehicles if not v.is_available()]
        if not rented:
            st.info("No vehicles are rented currently.")
        else:
            for v in rented:
                st.write(f"{v.vehicle_id} — {v.brand} {v.model}")
                if st.button("Return", key=f"return_{v.vehicle_id}"):
                    v.return_vehicle()
                    # clear customer record(s) who had this vehicle
                    for c in st.session_state.customers:
                        if c.rented_vehicle_id == v.vehicle_id:
                            st.write(f"Marked returned for customer: {c.name} ({c.license_no})")
                            c.rented_vehicle_id = None
                    st.success(f"{v.brand} {v.model} returned and now available.")

    # ---------------- Fleet Management ----------------
    with tab4:
        st.subheader("Fleet Management")
        df = []
        for v in st.session_state.vehicles:
            d = v.details()
            # add type-specific info
            if isinstance(v, Car):
                d["Type"] = "Car"
                d["Extra"] = getattr(v, "seating_capacity", "-")
            elif isinstance(v, Bike):
                d["Type"] = "Bike"
                d["Extra"] = getattr(v, "engine_capacity", "-")
            elif isinstance(v, Truck):
                d["Type"] = "Truck"
                d["Extra"] = getattr(v, "load_capacity", "-")
            df.append(d)

        try:
            import pandas as pd

            table = pd.DataFrame(df)
            st.dataframe(table)
        except Exception:
            # fallback
            for item in df:
                st.write(item)

        st.markdown("---")
        st.write("Delete a vehicle from fleet")
        remove = st.selectbox("Select vehicle to remove", [v.vehicle_id for v in st.session_state.vehicles])
        if st.button("Remove Vehicle"):
            v = find_vehicle(remove)
            if v:
                st.session_state.vehicles = [x for x in st.session_state.vehicles if x.vehicle_id != remove]
                st.success(f"Removed {remove} from fleet.")


if __name__ == '__main__':
    main()
