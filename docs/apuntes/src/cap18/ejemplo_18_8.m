function ejemplo_18_8()
  % Ejemplo 18.8 (Alexander y Sadiku, 3.ª ed., sección 18.4, p. 831): una senoide, con la transformada.
  % Figura 18.20: is = 10 sen 2t A sobre 2 Ω en paralelo con 4 Ω + 0.5 F; io es la de esa rama.
  % H(ω) = jω/(1 + j3ω); los impulsos de Is en ±2 dejan io = 2 Re{−j5 H(2) e^(j2t)}.
  % Respuesta del libro: io(t) = 3.288 cos(2t − 80.54°) A.
  w = 2;                      % rad/s
  H = 1i * w / (1 + 3i * w);  % Io/Is
  c = -5i * H;                % coeficiente de e^(j2t)
  amplitud = 2 * abs(c);
  fase = angle(c) * 180 / pi;
  printf('Io = %.6g A\n', amplitud);
  printf('fase de io = %.6g °\n', fase);
  printf('io(t) = %s A\n', sprintf('%.4g cos(2t − %.2f°)', amplitud, -fase));
end
