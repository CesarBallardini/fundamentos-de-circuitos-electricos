function problema_18_67()
  % Problema 18.67 (Alexander y Sadiku, 3.ª ed., sección 18.7): razón de Nyquist de una senc.
  % g(t) = senc(200πt) = sen(200πt)/(200πt).
  % Planteo: senc(Wt) ⇔ (π/W)·[rectángulo |ω| < W]: con W = 200π rad/s la señal llega hasta 100 Hz; fs = 2·100 Hz y
  % Ts = 1/fs.
  W = 200 * pi;            % rad/s: senc(Wt) ocupa |ω| < W
  f_max = W / (2 * pi);    % Hz
  fs = 2 * f_max;
  printf('tasa de Nyquist = %.6g Hz\n', fs);
  printf('período de Nyquist = %.6g s\n', 1 / fs);
end
