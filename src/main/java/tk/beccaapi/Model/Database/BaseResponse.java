package tk.beccaapi.Model.Database;

import org.springframework.http.HttpStatus;

public record BaseResponse(String message, HttpStatus status){}

