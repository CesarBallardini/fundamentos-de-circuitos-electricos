function problema_11_9()
  % Problema 11.9 (Alexander y Sadiku, 3.ª ed., sección 11.2): amplificador no inversor con carga RC.
  % Vo = Vs[1 + Zf/Zg]; I = Vo/(20 − j12) kΩ; P = |Irms|²·20 kΩ.
  Vs = 10 * exp(1i * deg2rad(30));       % V rms
  Zf = (10 + 6i) * 1e3; Zg = (2 + 4i) * 1e3;   % Ω
  Vo = Vs * (1 + Zf / Zg);
  I = Vo / ((20 - 12i) * 1e3);
  printf('Vo rms = %.6g%+.6gj V\n', real(Vo), imag(Vo));
  printf('P 20 kΩ = %.6g W\n', abs(I)^2 * 20e3);
end
