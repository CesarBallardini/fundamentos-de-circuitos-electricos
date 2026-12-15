function problema_3_91()
  % Problema 3.91 (Alexander y Sadiku, 3.ª ed., sección 3.9): polarización con divisor de base.
  % Thevenin de la base; LTK de entrada con IE = (1 + β) IB; LTK colector–emisor (figura 3.127).
  beta = 200;
  VBE = 0.7;   % V
  vth = 3*2e3/(6e3 + 2e3);   % V, Thevenin de la base
  rth = 6e3*2e3/(6e3 + 2e3);   % Ω
  IB = (vth - VBE)/(rth + (1 + beta)*400);   % A; LTK de entrada
  vo = (1 + beta)*IB*400;   % V
  printf('IB = %.6g μA\n', IB*1e6);
  printf('VCE = %.6g V\n', 9 - 5e3*beta*IB - vo);
  printf('vo = %.6g V\n', vo);
end
