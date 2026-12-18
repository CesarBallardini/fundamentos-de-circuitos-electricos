function problema_14_7()
  % Problema 14.7 (Alexander y Sadiku, 3.ª ed., sección 14.3): módulo a partir de la ganancia en decibeles.
  % |H| = 10^(HdB/20) para 0.05, −6.2 y 104.7 dB.
  desde_db = @(g) 10^(g / 20);
  printf('a) |H| = %.6g\n', desde_db(0.05));
  printf('b) |H| = %.6g\n', desde_db(-6.2));
  printf('c) |H| = %.6g\n', desde_db(104.7));
end
