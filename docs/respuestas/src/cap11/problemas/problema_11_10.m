function problema_11_10()
  % Problema 11.10 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia de los resistores de dos amplificadores.
  % Seguidor: Vs; entrada − del segundo: Vs; LCK en la entrada −: Vo2 = Vs. Ninguna R tiene tensión.
  R = 1e3; Vs = 1;                % Ω, V (cualquier valor da el mismo resultado)
  V_seguidor = Vs;                % salida del seguidor
  Vn = Vs;                        % entrada - del segundo (cortocircuito virtual)
  Vo2 = 2 * Vn - V_seguidor;      % LCK en la entrada -
  caidas = [V_seguidor - Vn, Vn - Vo2, Vs - Vo2];
  printf('P total resistores = %.6g W\n', sum(0.5 * caidas.^2 / R));
end
