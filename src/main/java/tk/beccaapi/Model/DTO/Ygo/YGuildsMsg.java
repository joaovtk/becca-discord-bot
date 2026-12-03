package tk.beccaapi.Model.DTO.Ygo;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;

public record YGuildsMsg(
    @NotNull 
    @NotBlank 
    String guildId,
    int msgCount
) {}
