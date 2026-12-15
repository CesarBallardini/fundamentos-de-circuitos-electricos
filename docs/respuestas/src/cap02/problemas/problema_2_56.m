function problema_2_56()
  % Problema 2.56 (Alexander y Sadiku, 3.ª ed., sección 2.7): tensión de un nodo con una delta.
  % Delta A-B-C a estrella y divisor de tensión (figura 2.120).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  [r_A, r_B, r_C] = delta_a_estrella(10, 30, 15);   % Ra = B-C, Rb = C-A, Rc = A-B
  r = par([35, r_A + par([r_B + 12, r_C + 20])]);   % vista desde A hacia la referencia
  printf('V = %.6g V\n', 100 * r / (16 + r));
end

function [r1, r2, r3] = delta_a_estrella(ra, rb, rc)
  % Estrella equivalente a la delta: R1 = Rb Rc/(Ra + Rb + Rc), etc. (Ra es el lado opuesto al terminal 1).
  suma = ra + rb + rc;
  r1 = rb * rc / suma;
  r2 = rc * ra / suma;
  r3 = ra * rb / suma;
end
