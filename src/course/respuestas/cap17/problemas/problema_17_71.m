function problema_17_71()
  % Problema 17.71 (Alexander y Sadiku, 3.ª ed., sección 17.7): el circuito del problema 17.39, como con PSpice.
  % Io/Vs = 1/(0.1 s^2 + 40.1 s + 60) sobre la serie de la cuadrada; forma de seno y ángulo de io.
  T = 2;   % período [s]
  w0 = 2 * pi / T;   % frecuencia fundamental [rad/s]
  a0 = 5;   % valor medio (cd)
  an = @(n) 0 * n;   % coeficientes de cos nω0t
  bn = @(n) 10 ./ (n * pi) .* mod(n, 2);   % coeficientes de sen nω0t
  c0 = a0;
  cn = @(n) (an(n) - 1j * bn(n)) / 2;   % coeficientes complejos
  h = @(s) 1 ./ (0.1 * s.^2 + 40.1 * s + 60);   % io/vs: 20 Ω, 50 mF a tierra, 40 Ω y 100 mH a tierra
  salida = @(n) h(1j * n * w0) .* cn(n);   % coeficientes de la salida
  cd_salida = 0;
  if c0 ~= 0
    cd_salida = real(c0 * h(0));   % cd de la salida, H(0) c0
  end
  c = salida(1:5);
  amplitudes = limpio(2 * abs(c));
  psi = limpio(mod(angle(c) * 180 / pi + 90 + 180, 360) - 180);   % ψn = φn + 90°
  psi(amplitudes == 0) = 0;   % sin amplitud, el ángulo no está definido
  printf('cd = %s\n', texto(limpio(cd_salida)));
  printf('A1…A5 = %s\n', texto(amplitudes));
  printf('ψ1…ψ5 = %s °\n', texto(psi));
end

function x = limpio(x)
  % Pone en cero los restos de redondeo (menos de 1e-12 de la escala) y quita el signo de los ceros.
  escala = max([1, abs(x(:)).']);
  re = real(x);
  im = imag(x);
  re(abs(re) < 1e-12 * escala) = 0;
  im(abs(im) < 1e-12 * escala) = 0;
  if all(im == 0)
    x = re + 0;
  else
    x = complex(re + 0, im + 0);
  end
end

function s = texto(x)
  % Números con 6 cifras separados por comas; un complejo se escribe a+bj.
  partes = cell(1, numel(x));
  for k = 1:numel(x)
    if imag(x(k)) == 0
      partes{k} = sprintf('%.6g', real(x(k)));
    else
      partes{k} = sprintf('%.6g%+.6gj', real(x(k)), imag(x(k)));
    end
  end
  s = strjoin(partes, ', ');
end
