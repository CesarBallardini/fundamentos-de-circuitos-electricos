function problema_de_practica_2_14()
  % Problema de práctica 2.14 (Alexander y Sadiku, 3.ª ed., sección 2.7, p. 56): de estrella a delta.
  % Figura 2.51: R1 = 10, R2 = 20, R3 = 40 Ω; Ra = suma/R1, Rb = suma/R2, Rc = suma/R3 (ecuaciones 2.53 a 2.55).
  % Respuesta del libro: Ra = 140 Ω, Rb = 70 Ω, Rc = 35 Ω.
  r1 = 10; r2 = 20; r3 = 40;   % Ω
  suma = r1*r2 + r2*r3 + r3*r1;
  printf('Ra = %.6g Ω\n', suma / r1);
  printf('Rb = %.6g Ω\n', suma / r2);
  printf('Rc = %.6g Ω\n', suma / r3);
end
