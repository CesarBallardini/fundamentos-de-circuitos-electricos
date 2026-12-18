function problema_11_94()
  % Problema 11.94 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): capacitores o una subestación nueva.
  % Qc = P(tan θ1 − tan θ2); capacidad liberada = 1000 − P/0.95 kVA; se compara costo y ahorro.
  P = 1e3 * 0.7;                                        % kW
  Qc = P * (tan(acos(0.7)) - tan(acos(0.95)));          % kVAR
  liberada = 1e3 - P / 0.95;                            % kVA
  costo = 30 * Qc; ahorro = 120 * liberada;
  if ahorro > costo
    conviene = 'sí: el ahorro supera al costo';
  else
    conviene = 'no: el costo supera al ahorro';
  end
  printf('a) capacitores = %.6g kVAR\n', Qc);
  printf('a) costo capacitores = %.6g USD\n', costo);
  printf('b) capacidad liberada = %.6g kVA\n', liberada);
  printf('b) ahorro = %.6g USD\n', ahorro);
  printf('c) conviene = %s\n', conviene);
end
