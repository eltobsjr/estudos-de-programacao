package br.edu.ifpi.DAO;

import br.edu.ifpi.Model.Endereco;
import jakarta.persistence.EntityManager;
import jakarta.persistence.EntityTransaction;
import br.edu.ifpi.JPAUtil;

/**
 * Singleton Pattern - Garante uma única instância de EnderecoDAO
 */
public class EnderecoDAO {
    private static EnderecoDAO instance;
    
    // Construtor privado para evitar instanciação externa
    private EnderecoDAO() {
    }
    
    // Método Singleton thread-safe (Lazy Initialization)
    public static synchronized EnderecoDAO getInstance() {
        if (instance == null) {
            instance = new EnderecoDAO();
        }
        return instance;
    }
    public void salvar(Endereco endereco) {
        EntityManager em = JPAUtil.getEntityManager();
        EntityTransaction tx = em.getTransaction();
        try {
            tx.begin();
            em.persist(endereco);
            tx.commit();
        } catch (Exception e) {
            if (tx.isActive()) tx.rollback();
            e.printStackTrace();
        } finally {
            em.close();
        }
    }
    public Endereco buscarPorId(Long id) {
        EntityManager em = JPAUtil.getEntityManager();
        try {
            return em.find(Endereco.class, id);
        } finally {
            em.close();
        }
    }
}
