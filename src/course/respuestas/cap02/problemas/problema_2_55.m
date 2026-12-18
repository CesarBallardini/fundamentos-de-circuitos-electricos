function problema_2_55()
  % Problema 2.55 (Alexander y Sadiku, 3.ª ed., sección 2.7): corriente de una fuente con una delta.
  % Delta T-L-R a estrella, reducción serie-paralelo e Io = 24/Req (figura 2.119).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  [r_T, r_L, r_R] = delta_a_estrella(40, 60, 20);   % Ra = L-R, Rb = R-T, Rc = T-L
  Req = r_T + par([r_L + 10, r_R + 50 + 20]);
  printf('Io = %.6g A\n', 24 / Req);
end

function [r1, r2, r3] = delta_a_estrella(ra, rb, rc)
  % Estrella equivalente a la delta: R1 = Rb Rc/(Ra + Rb + Rc), etc. (Ra es el lado opuesto al terminal 1).
  suma = ra + rb + rc;
  r1 = rb * rc / suma;
  r2 = rc * ra / suma;
  r3 = ra * rb / suma;
end
