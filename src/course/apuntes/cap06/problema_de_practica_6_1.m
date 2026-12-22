function problema_de_practica_6_1()
  % Problema de práctica 6.1 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 220): tensión y energía de un capacitor.
  % v = q/C y w = q^2/(2C) con C = 3 µF y q = 0.12 mC.
  % Respuesta del libro: 40 V, 2.4 mJ.
  C = 3e-6; q = 0.12e-3;  % F, C
  v = q / C;
  w = q^2 / (2 * C);
  printf('v = %.6g V\n', v);
  printf('w = %.6g mJ\n', w * 1e3);
end
