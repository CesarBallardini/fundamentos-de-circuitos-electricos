function problema_9_89()
  % Problema 9.89 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): un inductor que hace resistiva una carga.
  % La susceptancia -1/(omega L) cancela la de la carga: omega L = 1/B.
  omega = 2 * pi * 50e3;
  B = imag(1 / (200 + 1 / (1j * omega * 50e-9)));   % susceptancia de la carga
  printf('L = %.6g mH\n', 1 / (omega * B) * 1e3);
end
