function varargout = ejemplo_10_1()
  % Ejemplo 10.1 (Alexander y Sadiku, 3.a ed., seccion 10.2): analisis nodal en ca (figura 10.1), w = 4 rad/s.
  % Planteo MNA con fasores: incognitas [Vs; V1; V2; IV]. La fuente dependiente 2 ix entra al nodo 2,
  % con ix = jwC V1 (corriente del capacitor).
  % Respuesta del libro: ix = 7.59 cos(4t + 108.4 grados) A.
  w = 4;
  yR = 1/10; yC = 1j*w*0.1; yL1 = 1/(1j*w*1); yL2 = 1/(1j*w*0.5);
  A = [ yR, -yR,              0,          1;    % nodo s
       -yR,  yR + yC + yL1,  -yL1,        0;    % nodo 1
        0,  -yL1 - 2*yC,      yL1 + yL2,  0;    % nodo 2 (entra 2 Ix)
        1,   0,               0,          0];   % fuente: Vs = 20
  b = [0; 0; 0; 20];
  x = A \ b;
  Vs = x(1); V1 = x(2); V2 = x(3); IV = x(4);
  Ix = yC*V1;
  % Potencia compleja absorbida, S = V I* / 2 (fasores de amplitud).
  S = [(Vs - V1)*conj(yR*(Vs - V1)), V1*conj(Ix), (V1 - V2)*conj(yL1*(V1 - V2)), ...
       V2*conj(yL2*V2), Vs*conj(IV), (0 - V2)*conj(2*Ix)] / 2;
  r = struct('A', A, 'b', b, 'V1', V1, 'V2', V2, 'Ix', Ix, 'S', S, 'sumaS', sum(S));
  if nargout > 0
    varargout{1} = r;
  else
    printf('Ix = %.4f /%.2f grados A\n', abs(Ix), angle(Ix)*180/pi);
    printf('ix(t) = %.3f cos(4t + %.2f grados) A\n', abs(Ix), angle(Ix)*180/pi);
    printf('Suma de potencias complejas absorbidas: %.2e VA\n', abs(r.sumaS));
  end
end

%!test
%! r = ejemplo_10_1();
%! assert(abs(r.Ix), 7.59, 5e-3);
%! assert(angle(r.Ix)*180/pi, 108.4, 0.05);
%! assert(abs(r.sumaS), 0, 1e-9);
