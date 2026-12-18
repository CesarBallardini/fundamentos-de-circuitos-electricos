function problema_3_90()
  % Problema 3.90 (Alexander y Sadiku, 3.ª ed., sección 3.9): la tensión de entrada que da vo = 4 V.
  % IE = vo/500, IB = IE/(1 + β); vs = 10k IB + VBE + vo (figura 3.126).
  beta = 150;
  VBE = 0.7;   % V
  vo = 4;   % V
  IE = vo/500;   % A
  IB = IE/(1 + beta);   % A
  printf('vs = %.6g V\n', 10e3*IB + VBE + vo);
end
