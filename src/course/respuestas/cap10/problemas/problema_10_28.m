function problema_10_28()
  % Problema 10.28 (Alexander y Sadiku, 3.ª ed., sección 10.3): dos mallas con ramas RL y RC.
  % Fasores con w = 4 rad/s; mallas en sentido horario.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  w = 4;                                      % rad/s
  V2 = pol(20, -30);
  Z1 = 1 + 1i*w*1;                            % 1 Ω y 1 H
  Zm = 1 + 1/(1i*w*1);                        % 1 Ω y 1 F, la rama común
  Z2 = 1 + 1i*w*1;
  A = [Z1 + Zm,  -Zm;                         % malla 1
       -Zm,      Zm + Z2];                    % malla 2
  x = A \ [10; -V2];
  I1 = x(1);
  I2 = x(2);
  printf('I1 = %.6g%+.6gj A\n', partes(I1));
  printf('i1(t) = %s A\n', senoide(I1, w, 0));
  printf('I2 = %.6g%+.6gj A\n', partes(I2));
  printf('i2(t) = %s A\n', senoide(I2, w, 0));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end

function texto = senoide(X, w, constante)
  % La función del tiempo constante + suma de |X| cos(w t + angulo de X), en KaTeX, entre signos de dólar.
  % X: fasores (valor pico, referencia coseno); w: sus pulsaciones en rad/s.
  terminos = {};
  if abs(constante) > 1e-12
    terminos{end + 1} = numero(constante);
  end
  for k = 1:numel(X)
    if abs(X(k)) > 1e-12
      terminos{end + 1} = coseno(X(k), w(k));
    end
  end
  texto = ['$' strjoin(terminos, ' + ') '$'];
end

function texto = coseno(X, w)
  % El término |X| cos(w t + angulo de X) en KaTeX.
  if w == 1
    variable = 't';
  elseif w >= 1e4 && log10(w) == round(log10(w))
    variable = sprintf('10^{%d}t', round(log10(w)));
  else
    variable = [numero(w) 't'];
  end
  fase = angle(X) * 180 / pi;
  if fase <= -180 + 1e-9
    fase = 180;                         % el ángulo en (-180°, 180°]
  else
    fase = round(fase * 1e10) / 1e10;
  end
  if abs(fase) >= 1e-9
    signo = '+';
    if fase < 0
      signo = '-';
    end
    variable = sprintf('%s %s %s^\\circ', variable, signo, numero(abs(fase)));
  end
  amplitud = numero(abs(X));
  if strcmp(amplitud, '1')
    amplitud = '';
  end
  texto = sprintf('%s\\cos(%s)', amplitud, variable);
end

function texto = numero(x)
  % x con 4 cifras significativas, como lo escribe KaTeX (una potencia de 10 como «×10^n»).
  if abs(x) < 1e-12
    texto = '0';
    return
  end
  texto = sprintf('%.4g', x);
  k = strfind(texto, 'e');
  if ~isempty(k)
    texto = sprintf('%s\\times 10^{%d}', texto(1:k - 1), str2double(texto(k + 1:end)));
  end
end
