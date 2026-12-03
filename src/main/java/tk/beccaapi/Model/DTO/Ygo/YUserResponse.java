package tk.beccaapi.Model.DTO.Ygo;

import java.util.List;

import org.springframework.http.HttpStatus;

import tk.beccaapi.Model.Ygo.YUsers;

public record YUserResponse(String msg, HttpStatus status, List<YUsers> data) {
    
}
