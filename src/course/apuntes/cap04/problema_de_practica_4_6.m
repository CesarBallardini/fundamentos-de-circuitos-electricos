function problema_de_practica_4_6()
  % Problema de práctica 4.6 (Alexander y Sadiku, 3.ª ed., sección 4.4, p. 137): reducción por transformación de fuentes.
  % 5 A con 6 ∥ 3 Ω pasa a 10 V con 2 Ω; con los 5 V, 15 V con 2 Ω, que vuelve a 7.5 A con 2 Ω en el nodo 2.
  % Respuesta del libro: io = 1.78 A.
  r1 = 1 / (1/6 + 1/3);
  e1 = 5 * r1 + 5;
  i_total = e1 / r1 + 3;
  r_eq = 1 / (1/r1 + 1/7 + 1/(1 + 4));
  printf('Req = %.6g Ω\n', r_eq);
  printf('io = %.6g A\n', i_total * r_eq / 7);
end
