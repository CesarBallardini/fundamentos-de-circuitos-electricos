function problema_2_49()
  % Problema 2.49 (Alexander y Sadiku, 3.ª ed., sección 2.7): de delta a estrella.
  % R1 = Rb Rc/(Ra + Rb + Rc) y análogas: producto de los lados que llegan al terminal sobre la suma.
  [a1, a2, a3] = delta_a_estrella(12, 12, 12);
  [b1, b2, b3] = delta_a_estrella(10, 30, 60);   % Ra = b-c, Rb = c-a, Rc = a-b
  printf('a) R1 (a) = %.6g Ω\n', a1);
  printf('a) R2 (b) = %.6g Ω\n', a2);
  printf('a) R3 (c) = %.6g Ω\n', a3);
  printf('b) R1 (a) = %.6g Ω\n', b1);
  printf('b) R2 (b) = %.6g Ω\n', b2);
  printf('b) R3 (c) = %.6g Ω\n', b3);
end

function [r1, r2, r3] = delta_a_estrella(ra, rb, rc)
  % Estrella equivalente a la delta: R1 = Rb Rc/(Ra + Rb + Rc), etc. (Ra es el lado opuesto al terminal 1).
  suma = ra + rb + rc;
  r1 = rb * rc / suma;
  r2 = rc * ra / suma;
  r3 = ra * rb / suma;
end
