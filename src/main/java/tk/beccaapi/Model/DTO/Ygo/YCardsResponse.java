package tk.beccaapi.Model.DTO.Ygo;

import java.util.List;

import org.springframework.http.HttpStatus;

import tk.beccaapi.Model.Ygo.YCards;

public record YCardsResponse(String msg, HttpStatus status, List<YCards> data){

}