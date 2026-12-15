function problema_10_4()
  % Problema 10.4 (Alexander y Sadiku, 3.ª ed., sección 10.2): fuente controlada y resonancia paralelo.
  % Incógnitas [VA; I1]; las admitancias de 0.5 H y 2 µF se anulan a 10^3 rad/s y queda I1 = 0.
  w = 1e3;                                    % rad/s
  ZL = 1i*w*0.5;                              % j500 Ω
  ZC = 1/(1i*w*2e-6);                         % -j500 Ω
  A = [1,                   2000;             % I1 = (50 - VA)/2000
       -(1/ZL + 1/ZC),      1 + 30/ZC];       % LCK en A, con VB = 30 I1
  x = A \ [50; 0];
  I1 = x(2);
  if abs(I1) < 1e-12                          % el resultado exacto es I1 = 0
    I1 = 0;
  end
  printf('I1 = %.6g A\n', real(I1));
  printf('i1(t) = %.6g A\n', real(I1));
end
