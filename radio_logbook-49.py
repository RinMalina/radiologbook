# === Stage 49: Алиасы команд ===
# Project: RadioLogbook
import datetime


class RadioLogbook:
    def __init__(self):
        self.callsigns = {}
        self.contacts = []
        self.aliases = {}

    def add_callsign(self, callsign, name):
        self.callsigns[callsign] = name

    def add_contact(self, date, band, callsign, report, alias=None):
        if alias is not None:
            self.aliases[alias] = callsign
        self.contacts.append({
            "date": date,
            "band": band,
            "callsign": callsign,
            "report": report,
            "alias": alias,
        })

    def resolve_callsign(self, identifier):
        if identifier in self.callsigns:
            return identifier
        if identifier in self.aliases:
            return self.aliases[identifier]
        return identifier

    def log_contact_with_alias(self, date, band, alias, report):
        callsign = self.aliases.get(alias)
        if callsign is None:
            raise KeyError(f"Unknown alias: {alias}")
        self.add_contact(date, band, callsign, report, alias=alias)

    def log_contact_with_abbreviation(self, date, band, abbreviation, report):
        callsign = self.aliases.get(abbreviation)
        if callsign is None:
            raise KeyError(f"Unknown abbreviation: {abbreviation}")
        self.add_contact(date, band, callsign, report, alias=abbreviation)

    def resolve_band(self, band):
        band_map = {
            "HF": "High Frequency",
            "VHF": "Very High Frequency",
            "UHF": "Ultra High Frequency",
            "6m": "VHF",
            "2m": "VHF",
            "70cm": "UHF",
            "23cm": "UHF",
            "160m": "HF",
            "80m": "HF",
            "40m": "HF",
            "20m": "HF",
            "15m": "HF",
            "10m": "HF",
        }
        return band_map.get(band, band)

    def log_contact_with_band_alias(self, date, callsign, report, band):
        resolved_band = self.resolve_band(band)
        self.add_contact(date, resolved_band, callsign, report)

    def get_contact_by_callsign(self, callsign):
        return [
            contact for contact in self.contacts
            if self.resolve_callsign(contact["callsign"]) == callsign
        ]

    def get_contact_by_alias(self, alias):
        callsign = self.aliases.get(alias)
        if callsign is None:
            return []
        return self.get_contact_by_callsign(callsign)

    def get_contact_on_date(self, date):
        return [
            contact for contact in self.contacts
            if contact["date"] == date
        ]

    def get_contact_on_band(self, band):
        return [
            contact for contact in self.contacts
            if contact["band"] == band
        ]

    def get_unique_callsigns(self):
        return list(self.callsigns.keys())

    def get_band_statistics(self):
        statistics = {}
        for contact in self.contacts:
            band = contact["band"]
            if band not in statistics:
                statistics[band] = 0
            statistics[band] += 1
        return statistics

    def get_alias_statistics(self):
        alias_callsigns = {}
        for contact in self.contacts:
            if contact["alias"] is not None:
                alias_callsigns[contact["alias"]] = contact["callsign"]
        return alias_callsigns

    def export_log(self):
        log = []
        for contact in self.contacts:
            callsign = self.resolve_callsign(contact["callsign"])
            log.append({
                "date": contact["date"],
                "band": contact["band"],
                "callsign": callsign,
                "report": contact["report"],
                "alias": contact["alias"],
            })
        return log
