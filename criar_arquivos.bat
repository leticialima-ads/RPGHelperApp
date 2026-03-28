@echo off
echo Criando arquivos do sistema...

echo public enum MetodoContraceptivo { > MetodoContraceptivo.java
echo     NAO_SE_APLICA("Não se aplica"), >> MetodoContraceptivo.java
echo     NENHUM("Nenhum"), >> MetodoContraceptivo.java
echo     PILULA("Pílula anticoncepcional"), >> MetodoContraceptivo.java
echo     INJETAVEL("Injetável"), >> MetodoContraceptivo.java
echo     DIU("DIU"), >> MetodoContraceptivo.java
echo     IMPLANTE("Implante"), >> MetodoContraceptivo.java
echo     ADESIVO("Adesivo"), >> MetodoContraceptivo.java
echo     ANEL_VAGINAL("Anel vaginal"), >> MetodoContraceptivo.java
echo     PRESERVATIVO_MASCULINO("Preservativo masculino"), >> MetodoContraceptivo.java
echo     PRESERVATIVO_FEMININO("Preservativo feminino"), >> MetodoContraceptivo.java
echo     LAQUEADURA("Laqueadura"), >> MetodoContraceptivo.java
echo     VASECTOMIA("Vasectomia"), >> MetodoContraceptivo.java
echo     OUTROS("Outros"); >> MetodoContraceptivo.java
echo. >> MetodoContraceptivo.java
echo     private final String descricao; >> MetodoContraceptivo.java
echo. >> MetodoContraceptivo.java
echo     MetodoContraceptivo(String descricao) { >> MetodoContraceptivo.java
echo         this.descricao = descricao; >> MetodoContraceptivo.java
echo     } >> MetodoContraceptivo.java
echo. >> MetodoContraceptivo.java
echo     public String getDescricao() { >> MetodoContraceptivo.java
echo         return descricao; >> MetodoContraceptivo.java
echo     } >> MetodoContraceptivo.java
echo } >> MetodoContraceptivo.java

echo Arquivo MetodoContraceptivo.java criado!

echo import java.time.LocalDate; > Paciente.java
echo import java.time.Period; >> Paciente.java
echo import java.time.format.DateTimeFormatter; >> Paciente.java
echo. >> Paciente.java
echo public class Paciente { >> Paciente.java
echo     private String nome; >> Paciente.java
echo     private boolean diabetes; >> Paciente.java
echo     private LocalDate dataConsultaDiabetes; >> Paciente.java
echo     private boolean hipertensao; >> Paciente.java
echo     private LocalDate dataConsultaHipertensao; >> Paciente.java
echo     private boolean menorDeSeis; >> Paciente.java
echo     private boolean cadernetaEmDia; >> Paciente.java
echo     private boolean mulher25a64; >> Paciente.java
echo     private boolean preventivoEmDia; >> Paciente.java
echo     private MetodoContraceptivo metodoContraceptivo; >> Paciente.java
echo     private boolean homem; >> Paciente.java
echo     private boolean interesseVasectomia; >> Paciente.java
echo     private String microarea; >> Paciente.java
echo     private String endereco; >> Paciente.java
echo. >> Paciente.java
echo     public Paciente(String nome, String microarea, String endereco) { >> Paciente.java
echo         this.nome = nome; >> Paciente.java
echo         this.microarea = microarea; >> Paciente.java
echo         this.endereco = endereco; >> Paciente.java
echo         this.metodoContraceptivo = MetodoContraceptivo.NAO_SE_APLICA; >> Paciente.java
echo     } >> Paciente.java
echo. >> Paciente.java
echo     public boolean isPrioritario() { >> Paciente.java
echo         return (diabetes ^^ isConsultaDiabetesAtrasada()) || >> Paciente.java
echo                (hipertensao ^^ isConsultaHipertensaoAtrasada()) || >> Paciente.java
echo                (menorDeSeis ^^ !cadernetaEmDia) || >> Paciente.java
echo                (mulher25a64 ^^ !preventivoEmDia) || >> Paciente.java
echo                (homem ^^ interesseVasectomia); >> Paciente.java
echo     } >> Paciente.java
echo. >> Paciente.java
echo     public boolean isConsultaDiabetesAtrasada() { >> Paciente.java
echo         if (!diabetes || dataConsultaDiabetes == null) return false; >> Paciente.java
echo         LocalDate hoje = LocalDate.now(); >> Paciente.java
echo         Period periodo = Period.between(dataConsultaDiabetes, hoje); >> Paciente.java
echo         return periodo.getMonths() >= 1 || periodo.getYears() > 0; >> Paciente.java
echo     } >> Paciente.java
echo. >> Paciente.java
echo     public boolean isConsultaHipertensaoAtrasada() { >> Paciente.java
echo         if (!hipertensao || dataConsultaHipertensao == null) return false; >> Paciente.java
echo         LocalDate hoje = LocalDate.now(); >> Paciente.java
echo         Period periodo = Period.between(dataConsultaHipertensao, hoje); >> Paciente.java
echo         return periodo.getMonths() >= 1 || periodo.getYears() > 0; >> Paciente.java
echo     } >> Paciente.java
echo } >> Paciente.java

echo Arquivo Paciente.java criado!

echo import java.util.ArrayList; > RepositorioPacientes.java
echo import java.util.List; >> RepositorioPacientes.java
echo import java.util.stream.Collectors; >> RepositorioPacientes.java
echo. >> RepositorioPacientes.java
echo public class RepositorioPacientes { >> RepositorioPacientes.java
echo     private List<Paciente> pacientes; >> RepositorioPacientes.java
echo. >> RepositorioPacientes.java
echo     public RepositorioPacientes() { >> RepositorioPacientes.java
echo         this.pacientes = new ArrayList<>(); >> RepositorioPacientes.java
echo     } >> RepositorioPacientes.java
echo. >> RepositorioPacientes.java
echo     public void cadastrar(Paciente paciente) { >> RepositorioPacientes.java
echo         pacientes.add(paciente); >> RepositorioPacientes.java
echo     } >> RepositorioPacientes.java
echo } >> RepositorioPacientes.java

echo Arquivo RepositorioPacientes.java criado!

echo import java.util.List; > EstratificacaoService.java
echo. >> EstratificacaoService.java
echo public class EstratificacaoService { >> EstratificacaoService.java
echo     private RepositorioPacientes repositorio; >> EstratificacaoService.java
echo. >> EstratificacaoService.java
echo     public EstratificacaoService(RepositorioPacientes repositorio) { >> EstratificacaoService.java
echo         this.repositorio = repositorio; >> EstratificacaoService.java
echo     } >> EstratificacaoService.java
echo. >> EstratificacaoService.java
echo     public void gerarRelatorioEstratificacao() { >> EstratificacaoService.java
echo         System.out.println("\nRelatório gerado!"); >> EstratificacaoService.java
echo     } >> EstratificacaoService.java
echo } >> EstratificacaoService.java

echo Arquivo EstratificacaoService.java criado!

echo import java.util.Scanner; > SistemaMenu.java
echo. >> SistemaMenu.java
echo public class SistemaMenu { >> SistemaMenu.java
echo     public static void main(String[] args) { >> SistemaMenu.java
echo         System.out.println("Sistema funcionando!"); >> SistemaMenu.java
echo     } >> SistemaMenu.java
echo } >> SistemaMenu.java

echo Arquivo SistemaMenu.java criado!
echo.
echo Todos os arquivos foram criados!
pause