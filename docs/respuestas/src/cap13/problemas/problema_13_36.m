function problema_13_36()
  % Problema 13.36 (Alexander y Sadiku, 3.ª ed., sección 13.5): relaciones de tensión y corriente según los puntos.
  casos = 'abcd';
  s1 = [1 -1 -1 -1];   % +1 si el punto del primario está arriba, con el + de V1
  s2 = [-1 1 -1 -1];   % +1 si el punto del secundario está arriba, con el + de V2
  e2 = [1 -1 -1 1];    % +1 si I2 entra por el borne superior del secundario
  for k = 1:4
    % Regla 1: V2/V1 = s1 s2 n. Regla 2: N1 s1 I1 + N2 e2 s2 I2 = 0, así que I2/I1 = -s1 s2 e2/n.
    if s1(k) * s2(k) > 0
      tension = 'V2 = nV1';
    else
      tension = 'V2 = −nV1';
    end
    if -s1(k) * s2(k) * e2(k) > 0
      corriente = 'I2 = I1/n';
    else
      corriente = 'I2 = −I1/n';
    end
    printf('%s) = %s, %s\n', casos(k), tension, corriente);
  end
end
