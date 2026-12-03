package tk.beccaapi.Repo;

import java.util.List;

import org.springframework.data.mongodb.repository.MongoRepository;

import tk.beccaapi.Model.Database.Command;


public interface CmdRepo extends MongoRepository<Command, String>{
    List<Command> findByCmdName(String cmdName);
}
