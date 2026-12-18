function problema_4_91()
  % Problema 4.91 (Alexander y Sadiku, 3.ª ed., sección 4.10): rango de un puente con un potenciómetro de 50 Ω.
  % Equilibrio: Rx = Rp R3/R1; R3/R1 = 10/50 en a) y 100/50 en b), con R1 = 1 kohm elegido.
  r1 = 1000;   % elegido: es válido cualquier par con la razón pedida
  printf('a) R1 = %.6g Ω\n', r1);
  printf('a) R3 = %.6g Ω\n', r1 * 10 / 50);
  printf('b) R1 = %.6g Ω\n', r1);
  printf('b) R3 = %.6g Ω\n', r1 * 100 / 50);
end
