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
import tk.beccaapi.Model.DTO.Ygo.YUserRequest;
import tk.beccaapi.Model.DTO.Ygo.YUserResponse;
import tk.beccaapi.Model.Ygo.YUsers;
import tk.beccaapi.Repo.Ygo.YUsersRepo;

@RestController 
@RequestMapping ("/yugioh/users")
public class rcYUsers {
    private final YUsersRepo repo;
    private final MongoTemplate mongo;
    public rcYUsers(YUsersRepo repo,  MongoTemplate mongo){
        this.repo = repo;
        this.mongo = mongo;
    }

    @GetMapping("/add")
    public YUserResponse addUser(@RequestBody @Valid YUserRequest body){
        List<YUsers> empty = new ArrayList<YUsers>();
        if(body.userId() == null){
            return new YUserResponse("missing user ID", HttpStatus.BAD_REQUEST, empty);
        }else {
            YUsers query = repo.findByUserId(body.userId());

            if(query == null){
                YUsers user = new YUsers(body.userId(), body.yen(), "null");

                repo.save(user);
                return new YUserResponse("creating user", HttpStatus.ACCEPTED, empty);
            }else {

                return new YUserResponse("user already exists", HttpStatus.BAD_REQUEST, empty);
            }
        }
    }

    @GetMapping("/get")
    public YUserResponse fetchUser(@RequestBody @Valid YUserRequest body){
        YUsers query = repo.findByUserId(body.userId());
        if(query != null){
            List<YUsers> data = new ArrayList<YUsers>();
            data.add(query);
            return new YUserResponse("return user", HttpStatus.ACCEPTED, data);
        }else {
            List<YUsers> empty = new ArrayList<YUsers>();
            return new YUserResponse("user does not exist", HttpStatus.FORBIDDEN, empty);
        }
    }

    @GetMapping("/update")
    public YUserResponse editUser(@RequestBody @Valid YUserRequest body){
        List<YUsers> empty = new ArrayList<YUsers>();
        Query query = new Query();
        query.addCriteria(Criteria.where("userId").is(body.userId()));
        Update update = new Update();
        update.set("yen", body.yen());

        UpdateResult result = mongo.updateFirst(query, update, YUsers.class);
        if(result.getMatchedCount() == 0){
            return new YUserResponse("user is not alterate", HttpStatus.FORBIDDEN, empty);
        }else {
            List<YUsers> data = new ArrayList<YUsers>();
            data.add(repo.findByUserId(body.userId()));
            return new YUserResponse("user update", HttpStatus.ACCEPTED, data);
        }
    }

    @GetMapping("/all")
    public YUserResponse allUser(){
        List<YUsers> users = repo.findAll();
        return new YUserResponse("Return users", HttpStatus.ACCEPTED, users);
    }
}
