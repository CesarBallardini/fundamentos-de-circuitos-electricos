function problema_19_95()
  % Problema 19.95 (Alexander y Sadiku, 3.ª ed., sección 19.9): una escalera LC con una y22 dada.
  k = fraccion_continua([1 0 10 0 8], [1 0 5 0]);   % 1/y22 = (s^4 + 10s^2 + 8)/(s^3 + 5s)
  printf('L junto al puerto 2 = %.6g H\n', real(k(1)));
  printf('C en derivación = %.6g F\n', real(k(2)));
  printf('L en serie = %.6g H\n', real(k(3)));
  printf('C en serie junto al puerto 1 = %.6g F\n', real(k(4)));
end

function k = fraccion_continua(a, b)
  % Los k de la fracción continua de a/b alrededor de s -> inf (primera forma de Cauer): cada cociente es k s.
  k = [];
  while any(b)
    [q, r] = deconv(a, b);
    k(end + 1) = q(1);
    r(abs(r) <= 1e-9 * max(abs(a))) = 0;
    if ~any(r)
      break;
    end
    r = r(find(r, 1):end);   % sin los ceros de adelante
    a = b;
    b = r;
  end
end
