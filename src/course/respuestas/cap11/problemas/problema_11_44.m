function problema_11_44()
  % Problema 11.44 (Alexander y Sadiku, 3.ª ed., sección 11.6): potencia compleja que entrega una fuente.
  % LCK en c: (Vc − Vs)/Z1 + Vc/ZL + (Vc − 4Vc/ZL)/20 = 0; S = Vs Is* con fasores eficaces.
  omega = 2000;                          % rad/s
  Vs = 100 / sqrt(2);                    % V rms
  Z1 = 30 + 1 / (1i * omega * 40e-6);    % 30 Ω y 40 µF
  ZL = 1i * omega * 60e-3;
  Vc = (Vs / Z1) / (1 / Z1 + 1 / ZL + (1 - 4 / ZL) / 20);
  Is = (Vs - Vc) / Z1;
  printf('S entregada = %.6g%+.6gj VA\n', real(Vs * conj(Is)), imag(Vs * conj(Is)));
end
