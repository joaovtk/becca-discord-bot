package tk.beccaapi.Controller.Ygo;

import java.util.ArrayList;
import java.util.List;

import org.springframework.data.mongodb.core.MongoTemplate;
import org.springframework.data.mongodb.core.query.Criteria;
import org.springframework.data.mongodb.core.query.Query;
import org.springframework.data.mongodb.core.query.Update;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.mongodb.client.result.UpdateResult;

import jakarta.validation.Valid;
import tk.beccaapi.Model.DTO.Ygo.YCardsRequest;
import tk.beccaapi.Model.DTO.Ygo.YCardsResponse;
import tk.beccaapi.Model.DTO.Ygo.YUserResponse;
import tk.beccaapi.Model.Ygo.YCards;
import tk.beccaapi.Model.Ygo.YUsers;
import tk.beccaapi.Repo.Ygo.YCardsRepo;
import tk.beccaapi.Repo.Ygo.YUsersRepo;

@RestController
@RequestMapping("/yugioh/cards")
public class rcYCards {
    private final YCardsRepo repo;
    private final MongoTemplate mongo;
    private final YUsersRepo userRepo;
    public rcYCards(YCardsRepo repo, MongoTemplate mongo, YUsersRepo userRepo){
        this.repo = repo;
        this.userRepo = userRepo;
        this.mongo = mongo;
    }

    @GetMapping("/add")
    public YCardsResponse addUser(@RequestBody @Valid YCardsRequest body){
        List<YCards> empty = new ArrayList<YCards>();
        YCards query = repo.findByCardId(body.cardId());
        YUsers user = userRepo.findByUserId(body.userId());
        if(user == null){
            return new YCardsResponse("user is not exists", HttpStatus.BAD_REQUEST, empty);
        }else {
            if(query == null){
                YCards card = new YCards(body.userId(), body.cardId(), body.cardName(), body.imageUrl());

                repo.save(card);
                return new YCardsResponse("creating card", HttpStatus.ACCEPTED, empty);
            }else {
                return new YCardsResponse("card already exists", HttpStatus.BAD_REQUEST, empty);
            }
        }
    }   
    @GetMapping("/get")
    public YCardsResponse getGuild(@RequestBody @Valid YCardsRequest body){
        List<YCards> empty = new ArrayList<YCards>();
        YCards query = repo.findByCardId(body.cardId());
        if(query == null){
            return new YCardsResponse("The card does not exist", HttpStatus.BAD_REQUEST, empty);
        }else {
            if(query.getUserId() != body.userId()){
                List<YCards> data = new ArrayList<YCards>();
                data.add(query);
                return new YCardsResponse("returning values ​​to the card", HttpStatus.ACCEPTED, data);
            }else {
                return new YCardsResponse("The card does not exist", HttpStatus.BAD_REQUEST, empty);
            }
        }
    }
    @GetMapping("/update")
    public YCardsResponse editcard(@RequestBody @Valid YCardsRequest body){
        List<YCards> empty = new ArrayList<YCards>();
        Query query = new Query();
        query.addCriteria(Criteria.where("cardId").is(body.cardId()));
        Update update = new Update();
        update.set("cardName", body.cardName());
        update.set("imageUrl", body.imageUrl());

        UpdateResult result = mongo.updateFirst(query, update, YCards.class);
        if(result.getMatchedCount() == 0){
            return new YCardsResponse("card is not alterate", HttpStatus.FORBIDDEN, empty);
        }else {
            List<YCards> data = new ArrayList<YCards>();
            data.add(repo.findByCardId(body.cardId()));
            return new YCardsResponse("card update", HttpStatus.ACCEPTED, data);
        }
    }

    @GetMapping("/all")
    public YCardsResponse allCards(){
        List<YCards> cards = repo.findAll();
        return new YCardsResponse("Return users", HttpStatus.ACCEPTED, cards);
    }

}
