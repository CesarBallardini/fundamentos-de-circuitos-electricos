function problema_11_56()
  % Problema 11.56 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia compleja que entrega una fuente de corriente.
  % Z = 5 || [3 + j4 + (−j2 || 6)]; Va = Is Z; S = Va Is*.
  Is = 2 * exp(1i * deg2rad(30));   % A rms
  Zb = -2i * 6 / (6 - 2i);          % -j2 Ω || 6 Ω
  Zr = 3 + 4i + Zb;
  Z = 5 * Zr / (5 + Zr);
  Va = Is * Z;
  printf('S entregada = %.6g%+.6gj VA\n', real(Va * conj(Is)), imag(Va * conj(Is)));
end
