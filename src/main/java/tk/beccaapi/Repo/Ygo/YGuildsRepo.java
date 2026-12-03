package tk.beccaapi.Repo.Ygo;

import org.springframework.data.mongodb.repository.MongoRepository;

import tk.beccaapi.Model.Ygo.YGuilds;


public interface YGuildsRepo extends MongoRepository<YGuilds, String>{
    YGuilds findByGuildId(String guildId);
}
