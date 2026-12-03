package tk.beccaapi.Controller.Ygo;

import java.util.ArrayList;
import java.util.List;

import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.data.mongodb.core.query.Criteria;
import org.springframework.data.mongodb.core.query.Query;
import org.springframework.data.mongodb.core.query.Update;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.mongodb.client.result.UpdateResult;

import jakarta.validation.Valid;
import tk.beccaapi.Model.DTO.Ygo.YGuildsDrop;
import tk.beccaapi.Model.DTO.Ygo.YGuildsMsg;
import tk.beccaapi.Model.DTO.Ygo.YGuildsReponse;
import tk.beccaapi.Model.DTO.Ygo.YGuildsRequest;
import tk.beccaapi.Model.Ygo.YCards;
import tk.beccaapi.Model.Ygo.YGuilds;
import tk.beccaapi.Repo.Ygo.YGuildsRepo;
@RestController 
@RequestMapping("/yugioh/guilds")
public class rcYGuilds{
    public final YGuildsRepo repo;
    private final MongoTemplate mongo;
     public rcYGuilds(YGuildsRepo repo, MongoTemplate mongo){
        this.repo = repo;
        this.mongo = mongo;
    }

    @GetMapping("/add")
    public YGuildsReponse addGuilds(@RequestBody @Valid YGuildsRequest body){
        List<YGuilds> empty = new ArrayList<YGuilds>();
        YGuilds query = repo.findByGuildId(body.guildId());
        if(query == null){
            YGuilds guild = new YGuilds(body.guildId(), 0, 1, false);
            repo.save(guild);
            List<YGuilds> data = new ArrayList<YGuilds>();
            return new YGuildsReponse("creating guild", HttpStatus.ACCEPTED, data);
        }else {
            return new YGuildsReponse("guild already exists", HttpStatus.BAD_REQUEST, empty);
        }
        
    }

    @GetMapping("/get")
    public YGuildsReponse getGuild(@RequestBody @Valid YGuildsRequest body){
        List<YGuilds> empty = new ArrayList<YGuilds>();
        YGuilds query = repo.findByGuildId(body.guildId());
        if(query == null){
            return new YGuildsReponse("The guild does not exist", HttpStatus.BAD_REQUEST, empty);
        }else {
            List<YGuilds> data = new ArrayList<YGuilds>();
            data.add(query);
            return new YGuildsReponse("returning values ​​to the guild", HttpStatus.ACCEPTED, data);
        }
        
    }

    @PostMapping("/drop/set")
    public YGuildsReponse dropEvent(@RequestBody @Valid YGuildsDrop body){
        YGuilds guild = repo.findByGuildId(body.guildId());
        List<YGuilds> empty = new ArrayList<YGuilds>();
        Query query = new Query();
        query.addCriteria(Criteria.where("guildId").is(body.guildId()));
        Update update = new Update();
        update.set("dropEvent", !guild.getDropEvent());
        UpdateResult result = mongo.updateFirst(query, update, YGuilds.class);
         if(result.getMatchedCount() == 0){
            return new YGuildsReponse("guild is not alterate", HttpStatus.FORBIDDEN, empty);
        }else {
            List<YGuilds> data = new ArrayList<YGuilds>();
            data.add(repo.findByGuildId(body.guildId()));
            return new YGuildsReponse("drop event update", HttpStatus.ACCEPTED, data);
        }
    }
    
    
    @PostMapping("/drop/status")
    public YGuildsReponse status(@RequestBody @Valid YGuildsDrop body){
        List<YGuilds> empty = new ArrayList<YGuilds>();
        YGuilds query = repo.findByGuildId(body.guildId());
        if(query == null){
            return new YGuildsReponse("guild not found", HttpStatus.BAD_REQUEST, empty);
        }else {
            if(query.getDropEvent()){
                List<YGuilds> data = new ArrayList<YGuilds>();
                data.add(repo.findByGuildId(body.guildId()));
                // confirmação de que o comando tá ligado é passando um body com data
                return new YGuildsReponse("drop event enabled", HttpStatus.ACCEPTED, data);
            }else {

                // confirmação de que o comando tá desligado é passando um body empty
                return new YGuildsReponse("drop event disabled", HttpStatus.ACCEPTED, empty);
            }
        }
    }

    @PostMapping("/msg/add")
    public YGuildsReponse msgAdd(@RequestBody @Valid YGuildsMsg body){
        Query query = new Query();
        query.addCriteria(Criteria.where("guildId").is(body.guildId()));
        Update update = new Update();
        update.inc("msgCount", body.msgCount());
        UpdateResult result = mongo.updateFirst(query, update, YGuilds.class);
        List<YGuilds> empty = new ArrayList<YGuilds>();
        if(result.getMatchedCount() > 0){
            List<YGuilds> data = new ArrayList<YGuilds>();
            data.add(repo.findByGuildId(body.guildId()));
            return new YGuildsReponse("inc message count and "+body.msgCount(), HttpStatus.ACCEPTED, data);
        }else {
            return new YGuildsReponse("guild not found", HttpStatus.BAD_REQUEST, empty);
        }
    }

    
    @PostMapping("/msg/status")
    public YGuildsReponse msgStatus(@RequestBody @Valid YGuildsRequest body){
        YGuilds query = repo.findByGuildId(body.guildId());
        List<YGuilds> data = new ArrayList<YGuilds>();
        List<YGuilds> empty = new ArrayList<YGuilds>();
        if(query == null){
            return new YGuildsReponse("guild not found", HttpStatus.BAD_REQUEST, empty);
        }else {
            return new YGuildsReponse("Message count is "+query.getMsgCount(), HttpStatus.ACCEPTED, data);
        }
    }
    @GetMapping("/all")
    public YGuildsReponse allGuilds(){
        List<YGuilds> guilds = repo.findAll();
        return new YGuildsReponse("Return users", HttpStatus.ACCEPTED, guilds);
    }
}
