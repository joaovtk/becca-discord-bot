package tk.beccaapi.Model.DTO.Request;

import tk.beccaapi.Model.DTO.Enums.ParamsEvent;

public record  AddEvents(String cmd, String eventName, ParamsEvent params){}
