package tk.beccaapi.Model.DTO.Ygo;

import java.util.List;

import org.springframework.http.HttpStatus;

import tk.beccaapi.Model.Ygo.YGuilds;

public record YGuildsReponse(String msg, HttpStatus status, List<YGuilds> data){
    
}
