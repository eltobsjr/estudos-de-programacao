package br.edu.ifpi;
import jakarta.persistence.EntityManager;
import jakarta.persistence.EntityManagerFactory;
import jakarta.persistence.Persistence;

/**
 * Singleton Pattern - Garante uma única instância de EntityManagerFactory
 */
public class JPAUtil {
    private static JPAUtil instance;
    private static final EntityManagerFactory FACTORY = Persistence.createEntityManagerFactory("imobiliariaPU");
    
    // Construtor privado para evitar instanciação externa
    private JPAUtil() {
    }
    
    // Método Singleton thread-safe (Lazy Initialization)
    public static synchronized JPAUtil getInstance() {
        if (instance == null) {
            instance = new JPAUtil();
        }
        return instance;
    }
    
    public static EntityManager getEntityManager() {
        return FACTORY.createEntityManager();
    }
}
