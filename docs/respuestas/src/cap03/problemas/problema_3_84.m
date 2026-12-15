function problema_3_84()
  % Problema 3.84 (Alexander y Sadiku, 3.ª ed., sección 3.9): un modelo de transistor con dos fuentes controladas.
  % vo = 50 Io · 20k = 10⁶ Io; Io = (vo/100 − 3 mV)/4k; se despeja Io (figura 3.121).
  Io = 3e-3 / (1e6/100 - 4e3);   % A; de Io = (10⁶ Io/100 − 3 mV)/4k
  vo = 50*Io*20e3;
  printf('vo = %.6g V\n', vo);
  printf('Io = %.6g μA\n', Io*1e6);
end
