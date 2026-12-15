function ejemplo_2_14()
  % Ejemplo 2.14 (Alexander y Sadiku, 3.ª ed., sección 2.7, p. 55): de delta a estrella (figura 2.50).
  % Delta: Ra = 15 Ω (b-c), Rb = 10 Ω (c-a), Rc = 25 Ω (a-b). Ecuaciones (2.49) a (2.51).
  % Respuesta del libro: R1 = 5 Ω, R2 = 7.5 Ω, R3 = 3 Ω.
  Ra = 15; Rb = 10; Rc = 25;
  suma = Ra + Rb + Rc;
  printf('R1 = %.6g Ω\n', Rb * Rc / suma);   % brazo en a
  printf('R2 = %.6g Ω\n', Rc * Ra / suma);   % brazo en b
  printf('R3 = %.6g Ω\n', Ra * Rb / suma);   % brazo en c
end
