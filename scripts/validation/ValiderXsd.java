// Valide un document XML contre un schéma XSD avec la bibliothèque standard Java (javax.xml.validation).
// Usage : java ValiderXsd.java <schema.xsd> <document.xml>
import java.io.File;
import java.util.ArrayList;
import java.util.List;
import javax.xml.XMLConstants;
import javax.xml.transform.stream.StreamSource;
import javax.xml.validation.SchemaFactory;
import javax.xml.validation.Validator;
import org.xml.sax.ErrorHandler;
import org.xml.sax.SAXParseException;

public class ValiderXsd {
    public static void main(String[] args) throws Exception {
        SchemaFactory fabrique = SchemaFactory.newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI);
        Validator validateur = fabrique.newSchema(new File(args[0])).newValidator();
        List<String> erreurs = new ArrayList<>();
        validateur.setErrorHandler(new ErrorHandler() {
            public void warning(SAXParseException e) { }
            public void error(SAXParseException e) { erreurs.add("ligne " + e.getLineNumber() + " : " + e.getMessage()); }
            public void fatalError(SAXParseException e) { erreurs.add("FATAL ligne " + e.getLineNumber() + " : " + e.getMessage()); }
        });
        validateur.validate(new StreamSource(new File(args[1])));
        System.out.println(erreurs.size() + " erreur(s) de validation");
        erreurs.stream().limit(5000).forEach(System.out::println);
        System.exit(erreurs.isEmpty() ? 0 : 1);
    }
}
