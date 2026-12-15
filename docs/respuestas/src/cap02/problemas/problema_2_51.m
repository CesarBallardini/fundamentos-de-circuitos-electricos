function problema_2_51()
  % Problema 2.51 (Alexander y Sadiku, 3.ª ed., sección 2.7): un puente equilibrado y una delta.
  % a: puente equilibrado. b: delta A-M-C a estrella y serie-paralelo (figura 2.115).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  puente = par([10 + 10, 20 + 20]);                 % equilibrado: sin el 10 Ω central
  [r_A, r_M, r_C] = delta_a_estrella(20, 30, 10);   % Ra = M-C, Rb = C-A, Rc = A-M
  printf('a) Rab = %.6g Ω\n', par([30 puente]));
  printf('b) Rab = %.6g Ω\n', 25 + r_A + par([r_M + 5, r_C + 15]));
end

function [r1, r2, r3] = delta_a_estrella(ra, rb, rc)
  % Estrella equivalente a la delta: R1 = Rb Rc/(Ra + Rb + Rc), etc. (Ra es el lado opuesto al terminal 1).
  suma = ra + rb + rc;
  r1 = rb * rc / suma;
  r2 = rc * ra / suma;
  r3 = ra * rb / suma;
end
